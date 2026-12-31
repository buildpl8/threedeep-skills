# Let my agent work independently

## Situation

You want a graph to open from a selected file. Must you stay in the chat for every small decision?

## Example instruction

> Once I authorize implementation, work only in the graph view and its local tests. Open the selected graph and preserve selection on return. Stop if shared navigation must change. Report the diff and test results. Stop before deployment.

## Worked example

A developer selects payments.ts and opens the graph. The agent can keep the selection in the view. If it needs to change how every screen remembers state, the developer gets a new design decision before that edit.

## Check the result

Select A, open its graph and return. Repeat with B to catch a hard-coded selection. Inspect the diff for edits outside the agreed files.

## Counterexample

The graph opens, but Back loses the selection. Your agent suggests changing the shared router. What can it do now?

Report the failed return check and show why local state is insufficient. Pause before changing the router. Ask for a narrower option or review the expanded design and authorize it separately.

## Limits

The practice has been used internally. An accepted design alone grants no permission to edit or deploy.

Adapted from [The Agentic Developer’s Field Guide](https://blastradius.threedeep.tech/agentic-developer/field-guide/grounded-autonomy/), DT-001 · revision 0.6 · Observed. The sample instruction is illustrative. It grants no authority.
