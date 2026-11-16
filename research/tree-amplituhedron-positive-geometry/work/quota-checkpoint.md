# Quota stopping instruction

Owner instructed on 2026-11-15:

> Weekly quota is running low. Keep working until it drops to about 1%, then finish the current natural batch, pause the goal and check whether any subagent is still running.

This is a conditional pause request. Continue the original universal research goal while the weekly balance remains above approximately one percent. Do not mark the goal complete. At the threshold, finish and persist the current natural batch, sync if conflict-free, call the goal tool with status paused, and inspect the live agent tree. Ensure goal work does not continue through a running subagent after the pause.

The weekly quota is available in the current thread's local rollout metadata. Read only token-count event rate-limit fields, not credentials or unrelated conversation data. The current thread is 01a1e056-42e7-7233-8c66-79c47ef950e8, and its rollout is under the configured CODEX_HOME sessions/2026/11/15 directory.

Latest observed metadata at 2026-11-16T00:55:32.475Z:

* Limit: codex.
* Window: 10080 minutes, the weekly window.
* Used: 99%.
* Remaining: approximately 1%.

Check for a fresh rate-limit event during ongoing work and at natural batch boundaries. The goal's cumulative token count is not the weekly quota and must not substitute for this metadata.

The requested threshold has been reached. The natural research batch is complete; the root is performing final artifact checks, commit/sync, and the requested goal pause. All research agents reported completion. The authoritative post-pause live-agent check is recorded in the conversation. Continue from [the research checkpoint](resume-checkpoint.md) only after Owner resumes the goal. The universal proposition remains unresolved.
