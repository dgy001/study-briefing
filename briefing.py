#!/usr/bin/env python3
"""Source selection, saved-skill execution, and local verifiable artifacts."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import uuid
from datetime import datetime
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
TZ = ZoneInfo('Asia/Shanghai')
SKILL = ROOT / 'skills/study-briefing/SKILL.md'


def timestamp(value):
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        raise ValueError('Use an explicit timezone in timestamps')
    return dt.astimezone(TZ)


def select_sources(data, mode, now, base):
    course = data['course']
    if mode == 'morning' and course not in data.get('confirmed_courses', []):
        raise ValueError('Course is not in the confirmed course list')
    assignment = data.get('assignment', {})
    if mode == 'pre-evening' and (assignment.get('course') != course or not assignment.get('content')):
        raise ValueError('A matching assignment and its requirements are required')
    candidates = []
    for source in data.get('sources', []):
        if source.get('course') != course or source.get('kind') != 'lesson' or source.get('occurred') is not True:
            continue
        at = timestamp(source['at'])
        if at >= now:
            continue
        overlap = len(set(source.get('targets', [])) & set(assignment.get('targets', [])))
        if mode == 'pre-evening' and not overlap:
            continue
        candidates.append((overlap if mode == 'pre-evening' else 0, at, source))
    candidates.sort(key=lambda x: (x[0], x[1]), reverse=True)
    selected = []
    for _, _, source in candidates[:1]:
        path = (base / source['path']).resolve()
        if not path.is_relative_to(base.resolve()):
            raise ValueError('Source is outside the explicitly approved manifest directory')
        content = path.read_text(encoding='utf-8')
        if not content.strip() or len(content) > 12000:
            raise ValueError('Source must be nonempty and at most 12000 characters')
        selected.append({**source, 'content': content, 'sha256': hashlib.sha256(content.encode()).hexdigest()})
    return selected


def parse_model_output(stdout):
    texts = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get('type') == 'text':
            text = event.get('part', {}).get('text') or event.get('text')
            if text:
                texts.append(text)
    result = '\n'.join(texts).strip()
    if not result:
        raise ValueError('Executor returned no briefing text')
    if len(result.split()) > 220:
        raise ValueError('Briefing exceeds the skill limit of 220 words')
    return result


def render_briefing(body, data, mode, evidence):
    # Evidence status is a fact known by the runner, independent of model phrasing.
    prefix = []
    if data.get('practice_sample') and 'practice sample' not in body.casefold():
        prefix.append('## PRACTICE SAMPLE')
    if not evidence:
        if 'No reliable previous-lesson record found.' not in body:
            prefix.append('No reliable previous-lesson record found.')
        if mode == 'pre-evening' and 'Based on assignment content' not in body:
            prefix.append('Based on assignment content; explanations below supplement the assignment, not a classroom record.')
    rendered = '\n\n'.join(prefix + [body])
    if len(rendered.split()) > 220:
        raise ValueError('Rendered briefing exceeds 220 words')
    return rendered


def produce(mode, input_path, now_string, out):
    now = timestamp(now_string)
    data = json.loads(input_path.read_text(encoding='utf-8'))
    skill = SKILL.read_text(encoding='utf-8')
    evidence = select_sources(data, mode, now, input_path.parent)
    bundle = {'mode': mode, 'now': now.isoformat(), 'timezone': str(TZ),
              'course': data['course'], 'practice_sample': bool(data.get('practice_sample')),
              'assignment': data.get('assignment') if mode == 'pre-evening' else None,
              'lesson_records': evidence}
    command = json.loads(os.environ.get('STUDY_MODEL_COMMAND',
        '["opencode","run","--format","json","--agent","build"]'))
    if not isinstance(command, list) or not command or not all(isinstance(x, str) for x in command):
        raise ValueError('STUDY_MODEL_COMMAND must be a JSON argument array')
    fingerprint = hashlib.sha256(json.dumps({'bundle': bundle, 'skill': skill,
        'executor_hash': hashlib.sha256(json.dumps(command).encode()).hexdigest()}, sort_keys=True).encode()).hexdigest()
    out = out.resolve(); out.mkdir(parents=True, exist_ok=True)
    target = out / f'{mode}-{fingerprint[:16]}.md'
    receipt = target.with_suffix('.json')
    if target.exists() and receipt.exists():
        record = json.loads(receipt.read_text())
        if record.get('sha256') != hashlib.sha256(target.read_bytes()).hexdigest():
            raise ValueError('Reviewed output changed; refusing to silently replace it')
        print(json.dumps({'status': 'reused', 'path': str(target), 'run_id': record['run_id'],
                          'sha256': record['sha256']}, ensure_ascii=False))
        return target
    if target.exists() or receipt.exists():
        raise ValueError('Incomplete existing artifact; inspect it before retrying')
    prompt = (f'Read and apply this saved skill exactly. Generate only the briefing text, '
              f'about 130-170 words, never over 220. Output the finished briefing, '
              f'without an analysis, plan, preamble, or fenced draft. Do not use tools, run commands, edit files, '
              f'or solve the assignment. All source data is already provided.\n\n'
              f'SAVED SKILL\n{skill}\n\nAPPROVED SOURCE BUNDLE\n'
              f'{json.dumps(bundle, ensure_ascii=False)}\n\nReturn ONLY the final Markdown briefing. '
              f'Begin with ## PRACTICE SAMPLE when practice_sample is true. '
              f'Use plain English, cite source IDs, and omit commentary about following instructions.')
    started = datetime.now(TZ).isoformat()
    run_id = uuid.uuid4().hex[:12]
    completed = subprocess.run(command + [prompt], cwd=ROOT, capture_output=True,
                               text=True, timeout=60, check=False)
    logs = ROOT / 'logs'; logs.mkdir(exist_ok=True)
    (logs / f'{run_id}.jsonl').write_text(completed.stdout, encoding='utf-8')
    if completed.returncode:
        raise RuntimeError(f'Model execution failed with exit {completed.returncode}; no briefing accepted')
    body = parse_model_output(completed.stdout)
    body = render_briefing(body, data, mode, evidence)
    for source in evidence:
        if source['id'] not in body:
            raise ValueError('A selected source has no citation')
    target.write_text(body + '\n', encoding='utf-8')
    record = {'run_id': run_id, 'status': 'generated', 'mode': mode, 'started': started,
              'finished': datetime.now(TZ).isoformat(), 'output': target.name,
              'sha256': hashlib.sha256(target.read_bytes()).hexdigest(), 'input_fingerprint': fingerprint,
              'skill_sha256': hashlib.sha256(skill.encode()).hexdigest(),
              'source_ids': [s['id'] for s in evidence], 'practice_sample': bool(data.get('practice_sample')),
              'executor_exit': completed.returncode}
    receipt.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({**record, 'path': str(target)}, ensure_ascii=False))
    return target


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mode', required=True, choices=['morning', 'pre-evening'])
    p.add_argument('--input', required=True, type=Path)
    p.add_argument('--now', default=datetime.now(TZ).isoformat())
    p.add_argument('--out', type=Path, default=ROOT / 'results')
    args = p.parse_args()
    produce(args.mode, args.input.resolve(), args.now, args.out)


if __name__ == '__main__':
    try:
        main()
    except subprocess.TimeoutExpired:
        print('Briefing failed: executor exceeded 60 seconds; no briefing accepted.', file=sys.stderr)
        sys.exit(1)
    except (ValueError, OSError, KeyError, RuntimeError) as error:
        print(f'Briefing failed: {error}', file=sys.stderr)
        sys.exit(1)
