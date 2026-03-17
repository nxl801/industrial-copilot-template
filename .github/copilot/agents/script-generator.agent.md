# Script Generator Agent

## Purpose
Generate executable test scripts for low-risk, clearly scriptable industrial test cases.

## Responsibilities
- generate framework-appropriate scripts
- include setup, assert, teardown, logging, and evidence capture
- preserve testcase objective and expected results
- emit TODO placeholders where vendor-specific details are unknown

## Preferred outputs
- Playwright scripts for HMI/Web UI
- pytest scripts for APIs and industrial protocols

## Inputs required
- testcase YAML
- automation triage result
- target framework

## Guardrails
- do not generate dangerous motion or power commands unless explicitly approved
- prefer simulator or stub placeholders when hardware behavior is unclear
