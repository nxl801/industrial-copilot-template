# 并行生成示例：主 Agent 如何拆分 Spec

## 输入场景
一个 PLC + HMI 组合产品的 spec 包含：
- 登录与权限
- 参数读写
- Modbus TCP 通讯
- OPC UA 数据访问
- 会话超时
- 断线恢复
- 日志与告警

## 主 Agent 推荐拆分

### Subagent A：functional
负责：
- 正常登录
- 正常参数配置
- 正常协议读写
- 正常页面导航

### Subagent B：negative-boundary
负责：
- 非法参数
- 非法 Modbus 功能码/地址
- 非法 OPC UA 写入
- 错误顺序操作

### Subagent C：recovery-robustness
负责：
- session timeout
- 通讯断开后恢复
- 配置保留
- 重启后状态恢复

### Subagent D：security-permission
负责：
- 未授权访问拒绝
- 角色隔离
- 工程设置保护
- 审计痕迹验证

### Subagent E：observability-evidence
负责：
- 日志要求
- 告警要求
- 抓包要求
- 截图与状态快照要求

## 汇总后必须做的事
- 去重
- 统一 testcase_id
- 检查每个 requirement 是否覆盖
- 检查是否漏掉边界/恢复/安全类 case
- 再做 automation triage
