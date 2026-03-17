# HMI 示例链路：从 Spec 到 Playwright 脚本

## 1. 输入 Spec 片段

```text
4.2.1 Engineering settings shall be protected by authentication.
4.2.2 Unauthorized users shall not be able to modify engineering parameters.
4.2.3 The system shall return to the login page after session timeout.
```

## 2. 用 Prompt
- `01_spec_to_requirements.prompt.md`
- `02_requirements_to_testcases.prompt.md`
- `03_testcase_automation_triage.prompt.md`
- `hmi/hmi_testcase_to_playwright.prompt.md`

## 3. 推荐 Agent 流程
- `spec-analyst.agent.md`
- `test-designer.agent.md`
- `automation-triage.agent.md`
- `script-generator.agent.md`

## 4. 预期产物
- requirement YAML
- testcase YAML
- triage YAML
- Playwright script
- evidence checklist

## 5. 自动化边界
以下通常可自动化：
- 登录页跳转
- 工程设置访问控制
- Session timeout 后跳回登录页

以下通常不建议仅凭 UI 自动判断：
- 显示质量主观评价
- 触摸手感
- 与真实物理外设联动后的主观体验
