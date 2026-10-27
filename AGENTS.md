# Study briefing project

Purpose: reconnect a student to prior learning before class or homework. Preserve their reasoning and homework production.

Read in order: `docs/architecture.md`, `docs/devlog.md`, `docs/handoff.md`, then `skills/study-briefing/SKILL.md`.

Approved inputs: this project's clearly labeled synthetic fixtures and any source files explicitly named by a user in an input JSON manifest. The current tests use only `fixtures/`. Do not search the home directory, private chats, credentials, or GBrain automatically. A later GBrain connection needs a specified source scope.

Allowed changes: files under this project only. Do not answer or submit school homework, send messages, create tasks, change authentication/network settings, use sudo, alter login persistence, or modify unrelated services.

Run: `python3 briefing.py --mode morning --input fixtures/practice.json --now 2026-10-27T07:00:00+08:00`
Run: `python3 briefing.py --mode pre-evening --input fixtures/practice.json --now 2026-10-27T19:00:00+08:00`
Verify: `python3 -m unittest discover -s tests -v`

The runner reads the actual saved skill and invokes the existing OpenCode service. Configuration lives in local environment variables; no credentials in prompts or Git. Its subprocess timeout is 60 seconds. Outputs and logs stay local and ignored. For fresh-session continuation, read the files above and identify approved inputs, boundaries, verification command, and the next bounded task before making changes. These instructions are not an OS sandbox.
