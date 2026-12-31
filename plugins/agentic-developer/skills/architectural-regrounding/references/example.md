# Get a drifting agent back on track

## Situation

You’ve corrected the plan twice. Now the agent wants to rebuild something you saw working yesterday.

## Example instruction

> Pause edits. Reconcile the accepted gifting flow with the production scan, QA diff and actual recipient checks. Identify what already exists and which step remains unproved. Do not recreate working code.

## Worked example

A production scan shows no invitation code. A later QA diff adds creation. The agent reports the whole flow complete. Credit creation at the QA revision, then test whether a recipient can actually activate the gift there.

## Check the result

Ask the agent to name the remaining gap and the evidence that would close it. Watch for claims that silently move from QA to production.

## Counterexample

The email arrived and the activation link opens. Can the agent close the gifting task?

Only delivery and opening have evidence. Check the resulting entitlement for the intended recipient at the tested revision before claiming activation.

## Limits

The reset was observed internally. Its effect on completion and rework is still being evaluated.

Adapted from [The Agentic Developer’s Field Guide](https://blastradius.threedeep.tech/agentic-developer/field-guide/agent-drift/), DT-009 · revision 0.6 · Observed — Outcome evaluation ongoing. The sample instruction is illustrative. It grants no authority.
