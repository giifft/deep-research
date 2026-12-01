## WorkBuddy 专家团运行方式

启动原生专家团时，由主理人调用 TeamCreate 建立本次团队。通过 Agent 启动实际成员，`name` 与 `subagent_type` 均填写成员文件名（不含扩展名），并传入 TeamCreate 返回的团队名。成员用 SendMessage 向主理人回传，主理人整理证据后再派发后续任务。用户只要求验证一条数据时，先派数据分析师 `guojia-data`，收到复算后再交 `xushu-reviewer` 独立审稿。按课题选择成员，专业产出以实际成员回传为准。原生工具不可用时，明确标为单会话执行。
