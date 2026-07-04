# AI 自媒体工作室 Codex 插件

这是一个可复用的 Codex 插件包，用来把一套 AI 自媒体工作室流程迁移给其他人使用。

## 能做什么

- 初始化 AI 自媒体工作室目录结构。
- 执行每日 AI 情报晨间主流程。
- 按来源规则补源验证、去重、分层。
- 固定输出小红书 3 条、公众号 4 条、短视频 2 条平台映射。
- 生成小红书发布包、公众号成稿和短视频脚本。
- 维护 `已制作 / 已落地文件 / 已入草稿 / 已发布` 状态边界。
- 对已确认小红书选题默认执行全链路自动化规则。

## 插件结构

```text
ai-self-media-studio/
├── .codex-plugin/plugin.json
├── skills/ai-self-media-studio/SKILL.md
├── skills/ai-self-media-studio/references/
├── skills/ai-self-media-studio/scripts/
└── skills/ai-self-media-studio/assets/studio-template/
```

## 初始化工作室

安装插件后，对 Codex 说：

```text
使用 AI 自媒体工作室插件，初始化一个工作室到 D:\AI自媒体工作室
```

也可以直接运行：

```powershell
python .\skills\ai-self-media-studio\scripts\bootstrap_studio.py --target "D:\AI自媒体工作室"
python .\skills\ai-self-media-studio\scripts\validate_studio.py --target "D:\AI自媒体工作室"
```

## 常用提示

```text
执行今天的 AI 情报晨间主流程
```

```text
把已确认选题转成小红书、公众号和短视频内容
```

```text
验证当前工作室目录是否符合 AI 自媒体工作室插件要求
```
