# Execution, budget and recovery

Use a durable project-local manifest when supported; otherwise return it for the owner to save. Keep source assets and credentials outside the public skills repository. Avoid sending full project files to every model. Provide only relevant package slices plus IDs and revision pointers. Cache reusable authorized assets with exact revisions; never infer cache validity from a matching filename.

## Budget
Separate provider/account/unit ledgers (credits, currency, tokens); never add unlike units. Record ceiling, spent, reserved, and quote timestamp/source; distinguish unknown from zero. Use a fresh provider quote or a clearly labeled estimate; unknown ceiling or cost blocks paid work. For a proposed job, check spent + reserved + estimated cost ≤ authorized ceiling for that provider/account/unit. A quote is not a receipt. Include other simultaneous jobs in the reservation. Do not promise savings or assume a subscription includes API/MCP calls. Ask the owner to authorize a specific provider, task IDs, scope/revisions, maximum charge and expiry (if applicable).

## Jobs
Prepare a stable job ID and idempotency key for provider/account + task + exact input revision + settings. Reserve before submission, record provider receipt/job ID, and reconcile on status retrieval. If timeout or unknown outcome, do not resubmit blindly: check job history/receipt or ask owner to resolve; release reservations only after confirmed non-charge or actual settlement. Never automatically retry a charged operation. A repeat requires remaining authorization explicitly covering the retry; otherwise request it. Keep attempt logs and original outputs. Only mark succeeded if provider output exists; only mark accepted after independent review and required owner approval.

## Resume and repair
Validate revision scope and file availability. If a source changed, mark downstream stages stale and cancel only if supported and authorized; never delete source media. Use the QC report's evidence and owner, choose an edit/crop/replace if sufficient before a full regeneration, and retest. Never claim an external job or process is running without an actual tool result. No background promises from a chat-only environment.
