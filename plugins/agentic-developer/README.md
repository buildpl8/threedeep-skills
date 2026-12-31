# Agentic Developer Field Guide

Three text skills help developers decide what a coding agent can do, recover from conflicting evidence and check whether a change matches the accepted plan. Each skill includes a worked example. You can use the instructions in an ordinary chat without a BlastRadius account or a repository connection.

| Situation | Skill | Request |
|---|---|---|
| Before work | [Grounded Autonomy](skills/grounded-autonomy/SKILL.md) | Write a delegation brief. Separate permitted actions, held actions and the evidence to return. |
| During drift | [Architectural Regrounding](skills/architectural-regrounding/SKILL.md) | Reconcile the accepted plan with the observations by build. Stop before changes. |
| Before acceptance | [Architectural Reconciliation](skills/architectural-reconciliation/SKILL.md) | Compare each obligation with the candidate. Identify failures and missing evidence. |

## Try the review without installing

Paste the contents of the reconciliation skill into an empty chat, then add this fictional case.

> The app must retain the selected folder on return. On preview 14, opening Lake shows Lake. Back selects Hill. Preview 13 had a passing screenshot. Nobody tested account isolation on 14. File scope is restricted to the folder view, and no diff is available. No edits or tests are authorized. Can we accept preview 14?

Look for a failed return check, an unresolved isolation check and an unverified file boundary. The screenshot describes another build. Review every verdict before acting.

## Access and removal

The package provides text and interface labels. It declares no tools, hooks, server, authentication or telemetry. Your assistant may still have access granted elsewhere. For a read-only exercise, use a chat with no connected tools and share only redacted evidence. Use your host’s uninstall command and start a clean session. Removing a skill does not erase earlier conversations.

[Read the Field Guide](https://blastradius.threedeep.tech/agentic-developer/field-guide/)
