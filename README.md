# 📚 Study Briefing

> **One reusable AI skill, two daily review modes (morning & pre-evening)—zero external Python dependencies.**
>
> *轻量级学习简报调度器：单一技能驱动早间与睡前两种复盘模式，零第三方 Python 依赖，开箱即测。*

---

One saved skill, two review modes. Python 3.9+ and an existing approved OpenCode service are required; there are no Python package dependencies.

The checked-in fixtures are synthetic practice samples, not a personal classroom integration. Run from this project:

```sh
export PATH="$HOME/.opencode/bin:$PATH"
export STUDY_MODEL_COMMAND='["opencode","run","--server","http://172.17.0.1:4096","--format","json","--agent","build"]'
python3 -m unittest discover -s tests -v
python3 briefing.py --mode morning --input fixtures/practice.json --now 2026-10-27T07:00:00+08:00
python3 briefing.py --mode pre-evening --input fixtures/practice.json --now 2026-10-27T19:00:00+08:00
python3 briefing.py --mode pre-evening --input fixtures/missing-record.json --now 2026-10-27T19:00:00+08:00
```

The service address above is the existing endpoint reported by this student's approved school environment. Other installations should set their existing executor through `STUDY_MODEL_COMMAND`; do not start a replacement server. The runner reads `skills/study-briefing/SKILL.md` on every uncached run. No separate global installation is needed.

Read `docs/handoff.md` for actual verification status. `systemd` templates are proposals until the approved user manager and teacher-tested runner are available. They are not installed or enabled automatically. See `systemd/README.md`. Keep private inputs, outputs, logs, and credentials out of version control.
