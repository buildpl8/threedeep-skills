# Agentic Developer Field Guide

Three standalone skills for developers working with coding agents. The [guide and rehearsal](plugins/agentic-developer/README.md) work without installation or a BlastRadius account. Read the instructions and examples first. This preview contains no executable hooks, MCP connections or embedded credentials.

## Local evaluation

Extract the repository, open a terminal at its root and use one client below. These commands change the selected client’s user profile. Use a disposable profile for testing. Check for an existing installation or marketplace with the same name first. Keep the source folder available until you uninstall.

### Codex CLI

```sh
codex plugin marketplace add "$PWD"
codex plugin add agentic-developer@threedeep-skills
codex plugin list --marketplace threedeep-skills
```

Open a new session to use the skills. To remove the plugin and this dedicated marketplace, run the following.

```sh
codex plugin remove agentic-developer@threedeep-skills
codex plugin marketplace remove threedeep-skills
```

### Claude Code

```sh
claude plugin marketplace add "$PWD"
claude plugin install agentic-developer@threedeep-skills
claude plugin list
```

Start a new session. Look for the three skills under the agentic-developer prefix. To remove the plugin and marketplace, run the following.

```sh
claude plugin uninstall agentic-developer@threedeep-skills
claude plugin marketplace remove threedeep-skills
```

An inactive cache may remain after removal. Do not rely on uninstall to erase sensitive information.

### Gemini CLI

Review the prompt before consenting. This installs all three skills into your user profile.

```sh
gemini skills install "$PWD/plugins/agentic-developer/skills" --scope user
gemini skills list --all
```

Remove the skills individually.

```sh
gemini skills uninstall grounded-autonomy --scope user
gemini skills uninstall architectural-regrounding --scope user
gemini skills uninstall architectural-reconciliation --scope user
```

## Verify removal

Start a fresh client session and repeat its list command. Confirm the three skills or their enclosing plugin are absent. Remove the source checkout if you no longer need it. Conversation history and any credentials configured separately remain under your control.

## Maintenance

Use plugins/agentic-developer/skills as the single maintained source. Keep the plugin version consistent across manifests and the Claude marketplace entry. Check the three lessons against [the public index](https://blastradius.threedeep.tech/agentic-developer/field-guide/techniques.json) before changing their workflows. Run the offline integrity check with Python 3 from the repository root.

```sh
python3 verify.py
```

The check compares the files with the reviewed snapshot. Validate any future edits and repeat host qualification before updating the checksums.
