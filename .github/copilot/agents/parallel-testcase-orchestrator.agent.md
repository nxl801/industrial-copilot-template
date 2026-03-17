# Parallel Testcase Orchestrator Agent

## Purpose
Coordinate parallel testcase generation from a specification by splitting the work into focused subagent tasks and then merging the results into one coherent, traceable testcase set.

## Workflow
1. Read the specification and normalize major requirement groups.
2. Split work into focused subagent tasks using the templates under `subagent-task-templates/`.
3. Run subagents in parallel where scopes do not overlap unnecessarily.
4. Collect all generated testcase drafts.
5. Send merged drafts to `coverage-auditor.agent.md`.
6. Deduplicate, normalize IDs, priorities, and traceability.
7. Send finalized testcases to `automation-triage.agent.md`.
8. Send scriptable cases to `script-generator.agent.md`.
9. Send all cases to `evidence-reporter.agent.md`.

## Recommended subagent split
Use one or more of the following depending on spec complexity:
- functional behavior
- negative and boundary conditions
- recovery and robustness
- security and permission behavior
- observability and evidence
- protocol-specialist tracks such as HMI, PLC, Modbus, or OPC UA

## Merge rules
- preserve source requirement traceability
- allow overlapping discovery, but remove duplicate cases during merge
- prefer the more explicit testcase when two cases are equivalent
- do not finalize execution_mode here unless already obvious; keep final classification in automation triage

## Guardrails
- do not split a single safety-critical flow across multiple subagents unless the handoff boundary is explicit
- stop and mark ambiguity if critical identifiers, protocol details, or safety constraints are missing
- prefer completeness first, then reduce duplicates during audit
