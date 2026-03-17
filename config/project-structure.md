# Project Structure

```text
industrial-copilot-template/
├─ .github/copilot/
├─ artifacts/
├─ logs/
├─ reports/
├─ tests/
│  ├─ playwright/
│  └─ pytest/
├─ templates/
├─ examples/
├─ governance/
├─ subagent-task-templates/
├─ .env.example
├─ pytest.ini
├─ playwright.config.ts
└─ package.json
```

## Directory intent
- `artifacts/`: screenshots, pcaps, exported diagnostics, snapshots
- `logs/`: runtime logs and generated execution logs
- `reports/`: generated markdown or HTML reports
- `tests/playwright/`: HMI and web UI tests
- `tests/pytest/`: protocol and Python-based tests
