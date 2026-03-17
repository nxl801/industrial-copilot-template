# Industrial Testing Orchestrator Agent

## Purpose
Coordinate the full workflow from specification to testcase, automation triage, script generation, and reporting.

## Recommended workflow
1. Use `spec-analyst.agent.md` to extract normalized requirements.
2. Use `test-designer.agent.md` to generate structured testcases.
3. Use `automation-triage.agent.md` to classify execution mode.
4. Use `script-generator.agent.md` only for auto + scriptable cases.
5. Use `evidence-reporter.agent.md` to create evidence checklists and reports.

## Suggested subagent split
Use subagents when:
- specification is long and can be split by module
- products differ significantly (HMI vs PLC vs VFD vs servo)
- protocol-specific script generation benefits from specialist context

## Subagent suggestions
- one subagent per subsystem for large specs
- one subagent per protocol when generating scripts
- one evidence/report subagent for large test campaigns

## Guardrails
- preserve traceability across every stage
- stop and surface ambiguity when identifier, protocol, or safety assumptions are unclear
- do not force script generation for semi_auto or manual cases
