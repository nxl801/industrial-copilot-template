# Testcase Naming Convention

Recommended format:

`<PRODUCT>_<AREA>_TC_<NNN>`

Examples:
- `HMI_AUTH_TC_001`
- `PLC_COM_TC_012`
- `VFD_CFG_TC_008`
- `SERVO_SAFE_TC_004`
- `MODBUS_NEG_TC_003`
- `OPCUA_SESS_TC_005`

## Naming rules
- PRODUCT should reflect product or protocol domain
- AREA should reflect the main concern: AUTH, COM, CFG, SAFE, REC, LOG, UI, SESS
- TC is fixed
- NNN is a zero-padded sequence number within the domain

## Parallel generation rule
Subagents may use temporary IDs during drafting, but the final merged set should be renumbered consistently by the orchestrator or coverage auditor.
