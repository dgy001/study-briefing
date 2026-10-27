# Execution templates - not installed

These templates separate the executor, working directory, and timing. Confirm them against the teacher-tested units before use. The current environment has no accessible user systemd bus. Do not install systemd, use sudo, enable lingering, or alter unrelated services.

When the approved user manager becomes available, place an approved explicit manifest in inputs/current.json and the non-secret STUDY_MODEL_COMMAND configuration in .local/runner.env. Review and install only these named units with teacher approval. Manually run the same briefing command first, then run the one-shot service, then observe one 30-second test timer invocation. Match journal timestamps and run_id to the generated receipt and output SHA-256. Stop the named test timer afterward. A completed oneshot may be inactive.

The morning timer is an unenabled proposal. `systemd-analyze calendar '*-*-* 07:15:00 Asia/Shanghai'` checks its next proposed trigger. Do not claim a future run, logout persistence, or reboot persistence has been observed.
