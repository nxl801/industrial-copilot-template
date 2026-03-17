# OPC UA 示例链路：从需求到 pytest 脚本

## 1. 输入需求片段

```text
5.1.1 The server shall expose the configured endpoint.
5.1.2 The client shall be able to browse the configured namespace.
5.1.3 Authenticated users may read process variables according to role permissions.
5.1.4 Invalid or unauthorized write operations shall be rejected.
```

## 2. 推荐 Prompt 顺序
- `prompts/opcua/opcua_requirement_to_testcases.prompt.md`
- `03_testcase_automation_triage.prompt.md`
- `prompts/opcua/opcua_testcase_to_pytest.prompt.md`
- `05_evidence_pack_generator.prompt.md`
- `06_test_report_generator.prompt.md`

## 3. 推荐 Agent 流程
- `spec-analyst.agent.md`
- `test-designer.agent.md`
- `automation-triage.agent.md`
- `script-generator.agent.md`
- `evidence-reporter.agent.md`

## 4. 适合自动化的项
- endpoint discovery
- browse path validation
- node read verification
- role-based read/write rejection
- reconnect and session timeout behavior

## 5. 默认不直接自动化的项
- 通过真实写入触发危险输出或运动
- 未明确节点语义时的控制写操作
