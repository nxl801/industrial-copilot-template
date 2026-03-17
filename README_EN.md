# Industrial Copilot Template for Industrial Automation Testing

A reusable template repository for building AI-assisted testing workflows for industrial automation products, including:

- HMI
- PLC
- VFD / inverter
- Servo systems
- Modbus
- OPC UA

## What this repository provides

- Copilot instructions
- Prompt files
- Agent definitions
- Parallel testcase generation framework
- Coverage audit / dedup / gap-fill governance
- HMI / PLC / Modbus / OPC UA focused prompt packs
- Playwright / pytest starter engineering shell
- Structured templates for requirements, testcases, evidence, and reports

## Recommended workflow

```text
Spec
→ requirement extraction
→ parallel testcase generation
→ coverage audit
→ automation triage
→ script generation (only auto + scriptable cases)
→ evidence pack
→ report
```

## Key folders

- `.github/copilot/instructions/`
- `.github/copilot/prompts/`
- `.github/copilot/agents/`
- `templates/`
- `examples/`
- `governance/`
- `subagent-task-templates/`
- `tests/playwright/`
- `tests/pytest/`

## Quick start

```bash
git clone https://github.com/nxl801/industrial-copilot-template.git
cd industrial-copilot-template
cp .env.example .env
```

### Python side
```bash
python -m venv .venv
source .venv/bin/activate
pip install pytest
# add protocol dependencies as needed: pymodbus / opcua / asyncua / pyserial
pytest
```

### Playwright side
```bash
npm install
npx playwright install
npm run test:hmi
```

## Safety note
This repository intentionally takes a conservative approach:
- do not generate hazardous motion commands by default
- do not generate power-stage commands by default
- keep safety-sensitive scenarios as manual or semi-auto unless explicitly approved
- prefer simulator or stub placeholders when hardware behavior is unclear

## Chinese documentation
See [README.md](./README.md).

## License
MIT

## Copyright
Copyright (c) 2026 nxl801
