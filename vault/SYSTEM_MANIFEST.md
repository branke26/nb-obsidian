# Obsidian 知识系统成分清单（System Manifest）

> 给**人**和**任何新接入的 AI / Agent** 用 30 秒看懂整套系统的全部组成、真源归属、依赖关系与同步方式。

## 一、四层架构总览

```mermaid
flowchart TB
    L4["第 4 层：可选智能总控（Binder Bot，可插拔）\n自然语言调度 · 主动 recall 联想 · 微调 sync-check 兜底"]
    L3["第 3 层：薄 Skill 能力层（~/.agents/skills/，脱离 Bot 可独立用）\nnb-obsidian-save · nb-obsidian-capture · nb-precise-naming · nb-obsidian-tender"]
    L2["第 2 层：确定性代码内核（Python 3.10+，单测覆盖）\nvault_ops.py（diff/links/impact/recall/sync-check）· vault_write.py（硬护栏写入）· assemble.py"]
    L1["第 1 层：数据与规则真源（Obsidian 笔记库 + 本地 Git 时光机）\nAGENTS.md · 00-Inbox/10-Projects/20-Areas/30-MOC · 托管表"]
    L4 --> L3 --> L2 --> L1
```

## 二、单一事实来源（SSOT）分工表

每类规则全系统只在一个地方定义，其余文件只引用不复述，避免改一处漏改多处。

| 成分 | 位置 | 职责（唯一真源） | 谁需要读 |
| --- | --- | --- | --- |
| 全局宪法 | `AGENTS.md`（库根） | 禁区红线、目录分工、直写 vs 预览边界、变更传播入口 | 所有 Agent |
| 成分总览 | `SYSTEM_MANIFEST.md`（本页） | 系统 4 层零件、文件归属、依赖与 GitHub 双仓分工 | 人类 & 新 Agent |
| 使用说明 | `Obsidian 系统说明.md` | 日常交互方式、整理公理、多入口与复用示例 | 人类阅读 |
| 技术手册 | `Obsidian 系统维护手册.md` | 托管资产表规范、CLI 命令清单、备份/恢复与验收步骤 | 维护与排障 |
| 迭代记录 | `Obsidian 系统迭代记录.md` | 历史版本封存、已实施变更摘要、待调整反馈 | 升级复盘 |
| 确定性内核 | `~/.agents/skills/nb-obsidian-tender/scripts/` | `vault_ops.py`（只读审计/召回/同步检查）与 `vault_write.py`（硬护栏写入） | 所有读写工具 |
| 外部采集 | `~/.agents/skills/nb-obsidian-save/` | 抖音/链接/音视频/文稿取回、转写、组装落 `Raw/` 并登记 | 采集外部素材 |
| 片段捕获 | `~/.agents/skills/nb-obsidian-capture/` | Treasure（除命名外）、随记、表达抽屉的收录品味与落点 | 捕获思考/表达 |
| 精准命名 | `~/.agents/skills/nb-precise-naming/` | 反查领域术语、对比锚词与自造精准词（存词须明确授权） | 找词/存命名 |
| 整理治理 | `~/.agents/skills/nb-obsidian-tender/` | 审题、归位、合并三比、导读模板、写作规范与预览流程 | 查库/改旧/归位 |
| 管家总控（可选） | `~/.orca/bots/binder/` | `SOUL.md`（职责）、`MEMORY.md`（个人长期偏好）、`skills/binder-ops`（交接/复用/巡检） | 仅 Binder Bot |

> **联接约定**：`~/.claude/skills/nb-*` 为指向 `~/.agents/skills/nb-*` 的 Junction；`binder/.claude/skills` 与 `binder/.agents/skills` 均为指向 `binder/skills` 的 Junction，确保无旧副本分裂。

## 三、改动传播对照表（改了哪里 → 怎么联动）

| 你自己微调了什么 | 应该怎么传播同步 |
| --- | --- |
| 在 Obsidian 手改/移动/删除了笔记或 `Raw/` 文件 | 跑 `vault_ops.py sync-check`（或对 Binder 说「我刚微调了库，帮我同步一下」），自动检出 Git 差异、断链、失效导读与 `!Index-Raw` 缺漏，一键预览修齐 |
| 改了 `AGENTS.md`、目录名、表头或流程术语 | 跑 `vault_ops.py sync-check --term "<旧词>"`，一次性扫出全库规则与全部 Skill 的旧词残留，合并预览同步 |
| 改了 Skill 或脚本，想备份并共享给团队 | 在 `Branke_Dev\obsidian-system` 运行 `python -B export_system.py`，自动同步脱敏后的系统骨架与 Skill（绝不带私人笔记和个人 `MEMORY.md`），再 `git commit && git push` |

## 四、Git 与 GitHub 双仓分工

1. **私人笔记库（`Obsidian/` 本地 Git，可按需绑定私有仓库）**：
   - `.gitignore` 硬屏蔽 `00-Inbox/BrAn.KE/`、`.obsidian/`、`.trash/`、临时文件与凭证。
   - 作用：随时回滚的本地时光机 + 给 `sync-check` 提供精确微调 diff。**绝不推到公开仓库。**
2. **共享系统仓（`Branke_Dev\obsidian-system` → GitHub `branke26/obsidian-system`）**：
   - 只包含系统骨架文档、空表模板、脱敏后的 Binder 模板、确定性 CLI、核心 Skill 与导出/恢复脚本。
   - 作用：个人长期版本管理 + 团队直接克隆复用的标准化系统包，完全不含具体私人笔记。
