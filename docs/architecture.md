# Architecture

AGENTS.md sets project scope and continuation rules. SKILL.md defines the shared briefing procedure and mode-specific evidence decisions. briefing.py selects approved records, reads the saved skill, invokes the existing noninteractive model executor, validates the response, and records local artifacts. A service describes command and working directory; a timer describes when that service should run.

The manifest is an explicit source allowlist. Morning sorts completed lessons by time; pre-evening first requires relevance to assignment targets. Generated briefing receipts link the input, skill, source IDs, execution timestamps, and output SHA-256. Identical reruns reuse the verified artifact. An edited artifact is never silently replaced. The model is called once with a 60-second limit; no recursive agent tasks.

Only clearly labeled synthetic fixtures belong in Git. Real study inputs go in ignored inputs/. Outputs and model event logs are ignored. A source hash identifies content but is not evidence of classroom delivery.
