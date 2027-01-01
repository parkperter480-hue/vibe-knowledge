# vibe-knowledge

Park 的 vibe coding 知识视频共享账本，抖音账号“海岛邮筒📮”。星织（Muse）与 Codex 从这里拉取同一份当前状态，更新后推回。各期独立存放，最新进度见 [STATUS.md](STATUS.md)。

## 分期入口

- [第02期《合照》](episodes/02-hezhao/README.md) · V1.1 一分钟试片已出，待星织看片与 Park 真机验收
- [第01期《同步》](episodes/01-tongbu/) · 已于 2026-12-31 发布

## 制作技能 V3

从仓库打开 [vibe-knowledge-cinema](.agents/skills/vibe-knowledge-cinema/SKILL.md)。V3 沿用调用名 $vibe-knowledge-cinema。默认按一分钟设计，优先用物件、粒子和视角变化讲清一个概念，让同一个画面在揭晓前后有不同含义。已有个人安装时以本仓库路径为准。

- [粒子与三维](.agents/skills/vibe-knowledge-cinema/references/粒子与三维.md) · [五秒技术练习](.agents/skills/vibe-knowledge-cinema/assets/纸飞机.three.mjs) · [V2 存档](archive/v2/vibe-knowledge-cinema/SKILL.md)

- [视觉讲解方法](.agents/skills/vibe-knowledge-cinema/references/视觉讲解.md) · [《同步》复盘](.agents/skills/vibe-knowledge-cinema/references/同步复盘.md)
- [分镜表](.agents/skills/vibe-knowledge-cinema/assets/分镜表.md) · [选型、依赖和渲染](.agents/skills/vibe-knowledge-cinema/references/选型与渲染.md)
- 只试选型时，在仓库根目录执行以下命令。每对引号里写一个镜头。

```powershell
python .agents/skills/vibe-knowledge-cinema/scripts/render.py "两组相位曲线" "网页交互" "绕到月背" "写实材质"
```

## 协作

Park 定稿、选配乐和发布。Codex 负责文案、分镜、动画、渲染和验片，星织在 reviews/ 点评。开工拉取，读[协作约定](AGENTS.md)、[当前状态](STATUS.md)和[日志](LOG.md)。收工更新状态与日志并推送。视频、音源和第三方依赖留在仓库外。
