# Agent log

Add a dated entry each time you work with your AI coding agent, with the newest entry at the bottom. Each entry records what you asked the agent, what it produced, and what you checked or changed. Paste your key prompts in exactly as you typed them. Include at least one time the agent got something wrong, and how you caught it.

Copy this outline for each entry:

```markdown
## YYYY-MM-DD: What you worked on

- **Asked:** "Paste your prompt here."
- **Agent produced:** What it made or changed.
- **Checked or changed:** How you checked it, and what you fixed.
```

## 2026-12-03: Fix Pages publish artifact lookup

- **Asked:** "Fix the failing GitHub Actions job "publish"
Analyze the Actions logs, identify the root cause of the failure, and implement a fix.
Check run ID: 144643333078
Job URL: https://github.com/DavidGetongZhang/UIUC_housing/actions/runs/47215360268/job/144643333078"
- **Agent produced:** Added a 10-second wait after uploading the Pages artifact and before deploying it.
- **Checked or changed:** The failed run showed that artifact upload succeeded, but deployment immediately found no artifact metadata. Validated the workflow YAML and ran `git diff --check`.
