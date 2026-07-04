# Operating Rules

## Workspace Boundary

- The active studio directory is the only formal delivery directory.
- Governance folders are not daily content sinks.
- Old migration folders remain read-only unless the user explicitly asks to migrate or delete.
- Temporary files may be created outside the workspace only when the local environment requires it; final artifacts must be copied back into the studio workspace.

## Required Entry Files

Every studio workspace should have:

- `AGENTS.md`
- `WORKFLOW.md`
- `NOW.md`
- `01-采集/README.md`
- `02-选题/README.md`
- `03-内容制作/README.md`
- `07-参考规则/README.md`
- `07-参考规则/全平台信息源池.md`
- `07-参考规则/低Token实时采集方案.md`
- `07-参考规则/公众号信息源.md`
- `07-参考规则/信息来源规则-正式版.md`
- `07-参考规则/选题映射规则-正式版.md`

When rules conflict, apply `AGENTS.md`, `WORKFLOW.md`, and the user's newest explicit instruction first.

## Natural-Language Control Surface

The user may control the workflow with ordinary language:

- `确认`
- `删除`
- `改写`
- `继续讨论`
- `转小红书`
- `转公众号`
- `转短视频`
- `两个都做`

Do not require button-like workflows.

## Status Terms

- `已制作`: content has been generated in the conversation or file.
- `已落地文件`: target file exists and has passed UTF-8 read-back.
- `已入草稿`: a platform backend draft exists and was verified.
- `已发布`: live platform publishing was verified through list/detail or platform evidence.

Never collapse these states.
