# Verified work log

2026-10-27, Asia/Shanghai:
- Read the live school assignment and its complete Git Revision brief.
- Reused the existing authenticated school OpenCode environment. No replacement server was started.
- Built one shared saved skill and a runner that reads it for every uncached invocation.
- Eight retrieval/failure tests pass locally and in the school Linux environment.
- Morning selected the latest completed sample Git lesson on 26 October. Pre-evening selected the relevant older OOP lesson on 20 October, excluding the unrelated newer Git lesson and a future preparation file.
- Three actual model outputs were accepted: morning, pre-evening, and a missing-lesson-record fallback. All are visibly labeled practice samples. The missing-record output states its evidence gap and assignment-derived basis.
- Identical reruns reused the same reviewed output and matching SHA-256, without another model invocation.
- Early attempts exposed a planning-agent preamble, an overly literal practice-label check, and a 60-second executor timeout. Switched the generation role to Build, requested direct final output, accepted case-insensitive labels, and sanitized timeout errors. Only accepted final outputs are presented as successful evidence.
- Earliest scheduling blocker: systemctl --user cannot connect to the user scope bus; /run/user/1002 and its bus are absent. No sudo, systemd installation, or login persistence changes were attempted.
- systemd-analyze calendar parses the unenabled 07:15 Asia/Shanghai proposal; next calendar occurrence was 28 October 2026 at 07:15 CST (27 October at 23:15 UTC). This is a proposed trigger, not an observed timer run.
- Source review also caught a generated claim that Git cannot detect unstaged edits. Corrected the synthetic source emphasis and strengthened fact checking in the skill; the replacement output correctly distinguishes tracked modifications from staging. Required missing-record metadata is now rendered by the runner, independent of model wording.
- A private Git remote and usable push authentication are not available. No public repository was created and no unrelated remote was changed.

The final demonstration set uses the corrected source facts and the runner-controlled missing-evidence header. Generated files and logs remain excluded from Git.


2026-10-28, Asia/Shanghai:
- Confirmed the host runs systemd, but this student's UID 1002 has no login session or running user manager. Both user@1002.service and its runtime-directory unit are inactive/dead. Strictly host-verified localhost SSH rejected the existing authentication; no service or timer invocation was claimed.
- The user approved a new private study-briefing repository. Created https://github.com/dgy001/study-briefing, configured origin, and used a normal git push to publish main with the existing Git HTTPS authentication. No new authentication setup was needed.
- Re-read refs/heads/main through git ls-remote: it matched 8b8b0049df0488fe9b6e51b34cc43ee98b4e5c42. Opened the repository and verified Private visibility and the actual reusable source tree. The earlier inference from an unlogged-in gh CLI did not establish that normal Git authentication was unavailable; the actual push resolved that uncertainty.
- Updated these handoff notes. Runner, shared skill, fixtures and tests are unchanged from the previously verified source; accepted briefings and the eight tests were not rerun.
