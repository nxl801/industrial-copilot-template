# Parallel Testcase Generation Playbook

## Goal
Improve testcase completeness by using a main orchestrator plus specialist subagents, then auditing the merged result for gaps and duplicates.

## Recommended sequence
1. Main agent reads the spec and extracts requirement groups.
2. Main agent chooses a split strategy:
   - by requirement domain
   - by subsystem
   - by protocol
3. Main agent creates parallel subagent tasks using templates in `subagent-task-templates/`.
4. Subagents generate testcase drafts independently.
5. Main agent merges drafts into one candidate pool.
6. Coverage auditor checks completeness and duplicates.
7. Main agent requests targeted regeneration only for uncovered areas.
8. Automation triage classifies execution mode.
9. Script generator handles only auto + scriptable cases.
10. Evidence reporter produces final evidence checklist and report structure.

## Recommended default split for industrial specs
- functional
- negative-boundary
- recovery-robustness
- security-permission
- observability-evidence

## When to add protocol specialists
Add dedicated Modbus, OPC UA, HMI, or PLC specialists when the spec contains deep protocol or UI behavior that benefits from domain-specific testcase generation.

## Success criteria
- every requirement covered or explicitly marked uncovered
- duplicates recorded and reduced
- risk-sensitive cases preserved
- evidence expectations defined
- script generation limited to safe, deterministic cases
