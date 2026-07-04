---
name: ai-self-media-studio
description: Run a Chinese AI self-media studio workflow in Codex. Use when the user wants to initialize or operate an AI 自媒体工作室; execute daily AI news collection, source verification, topic screening, platform mapping, Xiaohongshu packages and publishing workflow, WeChat public-account drafts, Douyin/short-video scripts, workflow status tracking, read-back verification, or package the studio logic for reuse.
---

# AI 自媒体工作室

Use this skill to operate a portable AI self-media content studio. The workflow is designed for Chinese AI news and AI-tool content, with strict source verification, date isolation, platform-specific rewriting, and status separation.

## Start Here

1. Read `references/operating-rules.md`.
2. If initializing a new workspace, run `scripts/bootstrap_studio.py`.
3. If executing the daily morning flow, read `references/daily-morning-flow.md` and `references/source-rules.md`.
4. If converting confirmed topics, read only the relevant platform reference:
   - Xiaohongshu: `references/xiaohongshu-workflow.md`
   - WeChat public account: `references/wechat-public-account-workflow.md`
   - Short video / Douyin: `references/short-video-workflow.md`
5. Before reporting completion, run `scripts/validate_studio.py` or manually read back every target file with UTF-8.

## Non-Negotiable Rules

- Keep the active formal workspace in one directory chosen by the user. Do not write daily assets into governance folders or old migration folders.
- Verify sources before generating topics. Do not use old material as today's new information.
- Daily full flow must create at least 20 deduplicated news items, layered as `重要 / 次要 / 普通`.
- Platform mapping must output Xiaohongshu 3 topics, WeChat public account 4 topics, and short video 2 topics.
- Confirmed Xiaohongshu topics are full-chain authorized by default: package, image generation, D-drive copy, publish, list/detail read-back, and publish record. Stop only on source conflicts, image-generation unavailability, account/credential issues, publishing failure, read-back failure, or image count/order/path mismatch.
- Do not auto-publish WeChat public-account or short-video content unless the user explicitly confirms publishing for that platform.
- Only report `已落地文件` after UTF-8 read-back succeeds.
- Always separate `已制作 / 已落地文件 / 已入草稿 / 已发布`.

## Workspace Bootstrap

Run from this skill directory:

```powershell
python .\scripts\bootstrap_studio.py --target "D:\AI自媒体工作室"
python .\scripts\validate_studio.py --target "D:\AI自媒体工作室"
```

The bootstrap script copies the bundled template from `assets/studio-template/` and creates the required folder tree.

## Output Discipline

For daily work, update the workspace `NOW.md` with:

- current date and execution time,
- news pool count and layer counts,
- platform candidate counts,
- generated file paths,
- failed or restricted items,
- current stopping point,
- status split: `已制作 / 已落地文件 / 已入草稿 / 已发布`.

For content production, each platform topic gets its own directory under `03-内容制作/<平台>/YYYY-MM-DD-主题名`.
