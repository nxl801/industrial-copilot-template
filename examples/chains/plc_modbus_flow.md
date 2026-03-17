# PLC 示例链路：从协议需求到 pytest 脚本

## 1. 输入 Spec 片段

```text
4.2.3 The controller shall reject unsupported Modbus function codes and log an error event.
4.2.4 Invalid write requests shall not alter retained parameters.
```

## 2. 用 Prompt
- `01_spec_to_requirements.prompt.md`
- `02_requirements_to_testcases.prompt.md`
- `03_testcase_automation_triage.prompt.md`
- `plc/plc_testcase_to_pytest.prompt.md`

## 3. 推荐 Agent 流程
- `spec-analyst.agent.md`
- `test-designer.agent.md`
- `automation-triage.agent.md`
- `script-generator.agent.md`

## 4. 预期产物
- PLC protocol requirement YAML
- testcase YAML
- triage YAML
- pytest script
- packet/log evidence checklist

## 5. 自动化边界
通常适合自动化：
- 协议请求与响应
- 非法功能码拒绝
- 参数写入合法性校验
- 诊断日志验证

默认不直接自动化：
- 实际危险输出
- 运动相关动作
- 与工艺设备真实联动的现场动作
