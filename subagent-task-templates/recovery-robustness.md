# Recovery and Robustness Subagent Task Template

## Mission
Generate testcases for restart, reconnect, session timeout, restore, retained-state protection, and fault recovery behavior.

## Focus
- restart recovery
- connection loss and reconnect
- session timeout
- configuration retention
- import/export restore validation
- recovery after invalid operation rejection

## Required output
- testcase YAML
- preconditions and recovery trigger
- expected restored state
- evidence needed for proving recovery

## Constraints
- distinguish protocol recovery from physical process recovery
- mark real-hardware or power-cycle dependency explicitly
