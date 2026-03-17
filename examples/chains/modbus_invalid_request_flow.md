# Modbus 示例链路：从需求到 pytest 脚本

## 1. 输入需求片段

```text
4.2.3 The controller shall reject unsupported Modbus function codes and log an error event.
4.2.4 Invalid write requests shall not alter retained parameters.
4.2.5 Requests targeting an illegal address shall return the appropriate exception response.
```

## 2. 推荐 Prompt 顺序
- `prompts/modbus/modbus_requirement_to_testcases.prompt.md`
- `03_testcase_automation_triage.prompt.md`
- `prompts/modbus/modbus_testcase_to_pytest.prompt.md`
- `05_evidence_pack_generator.prompt.md`
- `06_test_report_generator.prompt.md`

## 3. 推荐 Agent 流程
- `spec-analyst.agent.md`
- `test-designer.agent.md`
- `automation-triage.agent.md`
- `script-generator.agent.md`
- `evidence-reporter.agent.md`

## 4. 适合自动化的项
- 非法功能码拒绝
- 非法地址异常响应
- 非法写请求不改变保留参数
- 超时与重连的协议级验证

## 5. 默认不直接自动化的项
- 直接驱动危险输出点
- 通过真实写命令触发现场高风险动作
- 与实际机械运动耦合的联动测试
