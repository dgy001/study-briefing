# Study Briefing · 课前与晚自习前的学习简报

A single [study skill](skills/study-briefing/SKILL.md) selects different evidence for morning review and pre-evening homework preparation. The repository includes synthetic fixtures so you can verify selection without connecting an account.

## Test offline

Use Python 3.9 or later. No third-party Python packages or model credentials are needed for these tests.

```sh
python3 -m unittest discover -s tests -v
```

The tests cover the latest completed class, earlier relevant material, irrelevant sources, missing evidence and malformed output.

## Generate a practice briefing

Generation requires an approved OpenCode executor. Set `STUDY_MODEL_COMMAND` locally to the JSON argument array for that installation. The runner defaults to `["opencode","run","--format","json","--agent","build"]`. Review the [architecture](docs/architecture.md) and [handoff](docs/handoff.md) before using a provider.

```sh
python3 briefing.py --mode morning --input fixtures/practice.json --now 2026-10-27T07:00:00+08:00
python3 briefing.py --mode pre-evening --input fixtures/practice.json --now 2026-10-27T19:00:00+08:00
```

早间模式回顾上过的课，晚自习前模式按任务选择相关资料。示例使用虚构数据。个人输入、生成结果和日志留在本机。仓库中的 [systemd 模板](systemd/README.md) 需要单独配置，默认不会启用。
