# Daily Morning Flow

Use Beijing time / Asia-Shanghai to determine `YYYY-MM-DD`.

## Read Order

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `NOW.md`
4. `01-采集/README.md`
5. `02-选题/README.md`
6. `07-参考规则/README.md`
7. `07-参考规则/全平台信息源池.md`
8. `07-参考规则/低Token实时采集方案.md`
9. `07-参考规则/公众号信息源.md`
10. `07-参考规则/信息来源规则-正式版.md`
11. `07-参考规则/选题映射规则-正式版.md`

## Date Isolation

Only read:

- `01-采集/inbox/YYYY-MM-DD`
- `01-采集/transcripts/YYYY-MM-DD`

Do not read old dates or historical imports as today's new platform material. If both directories have no user-added Douyin/Xiaohongshu material, write exactly:

`今天无董事长新增抖音/小红书采集素材`

## Source Flow

1. Check core radar sources.
2. Build a raw lead pool.
3. Deduplicate by `主体 + 核心动作 + 时间窗口`.
4. Fill category gaps.
5. Verify key facts against official or authoritative sources.
6. Produce at least 20 final news items.
7. Map platform topics.

## Required Files

- `01-采集/inbox/YYYY-MM-DD/YYYY-MM-DD-正式采集记录.md`
- `02-选题/每日初筛/YYYY-MM-DD-AI情报初筛.md`
- `02-选题/待确认/YYYY-MM-DD-平台推荐待确认.md`
- `02-选题/待确认/YYYY-MM-DD-今日执行方案.md`
- update `NOW.md`

## Final Report

Only report:

- date,
- news pool total and layer counts,
- Xiaohongshu 3 topics,
- WeChat public-account 4 topics,
- short-video 2 topics,
- UTF-8 read-back verified paths,
- failures/restricted items,
- current stopping point.
