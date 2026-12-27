# nb-obsidian

我自己平时用的 Obsidian + AI 笔记骨架，整理成一个通用版，方便自己维护，也方便团队共享。  
仓库里只放通用规则、空表模板、Python 小脚本、Skill 和脱敏后的 Binder 模板——**不含任何具体笔记、个人记忆或密钥**。

---

## 设计理念

没什么宏大目标，搭这套东西主要就图两件事：**平时记东西不费劲，能偷懒的地方尽量交给脚本和 AI。**

### 1. 用「宝藏（Treasure）」留住好问题
受费曼学习法启发，专门留了一张 `!Treasure.md`。  
平时遇到模糊但卡住自己的问题、刚分清的概念、一个顺口的精准叫法，或者一条有用的观察，先随手记进去。当下没有答案没关系，记录问题本身往往比立刻找答案更重要；留着慢慢放，以后看到新材料自然会联上。

### 2. 用 PARA 减少存档时的纠结
人的想法本来就是零散的。目录沿用 PARA（`00-Inbox` 收件箱 / `10-Projects` 在途项目 / `20-Areas` 长期领域 / `40-Archives` 归档），主要是不想在“这篇到底该放哪”上消耗精力。  
临时念头丢随记，外部素材丢 `Raw/`；一时想不好归哪、或者某篇笔记先孤立放着都没关系，别因为整理打断思路。

### 3. 拆与合：独立笔记 × 跨文件夹 MOC
只囤长文容易沉底，全拆成碎片又不好串起来。这里用最简单的“拆”和“合”：
- **拆**：原文照存，里面值得复用的观点、方法或概念，可以单独拎成一篇；
- **合**：真要理清某个课题、概念或事件时，不受文件夹限制，按当下的目的拉一张 **MOC 思维地图** 把相关笔记串起来。

文件夹管存放，MOC 管串思路。

### 4. 人定方向，杂活交给脚本和 AI（为了更多地偷懒）
人只管提问题、定结构和做最后确认；像算编号、查重、改名修双链、翻旧笔记、微调后查漏补缺这些重复杂活，都交给脚本和 AI 干。  
**说到底是为了更多地偷懒**，同时所有改动都先给预览再落盘，避免库被悄悄改乱，自己心里始终有数。

---

## 系统结构

```mermaid
flowchart TB
    L4["第 4 层：可选管家（Binder Bot，可插拔）\n自然语言调度 · 主动搜旧笔记 · 负责变更传播"]
    L3["第 3 层：Skill 能力层（脱离 Bot 可单独用）\n核心 2 件：nb-obsidian-capture · nb-obsidian-tender\n选配 4 件：save · precise-naming · outline-distiller · article-relation"]
    L2["第 2 层：Python 脚本工具（带单测）\nvault_ops.py（查链接 / 本地搜索 / 同步检查）· vault_write.py（自动编号 / 安全改名与移入回收站）"]
    L1["第 1 层：Obsidian 笔记库 + 本地 Git\nAGENTS.md · SYSTEM_MANIFEST.md · PARA 目录 · 托管表"]
    L4 --> L3 --> L2 --> L1
```

| 目录 | 包含内容 | 用途 |
| --- | --- | --- |
| `vault/` | `AGENTS.md`、`CLAUDE.md`、`SYSTEM_MANIFEST.md`、`.gitignore` | 放进 Obsidian 库根目录的通用规则与结构清单 |
| `templates/` | 空 `!Treasure.md`、`!Index-Raw.md`、`!Index-领域模板.md`、`YYYY-随记.md` | 新建库时的空表与导读模板 |
| `skills/` | **核心 2 件**：`nb-obsidian-capture`（记）、`nb-obsidian-tender`（理）<br>**选配 4 件**：`nb-obsidian-save`（外部采集）、`nb-precise-naming`（找精准词）、`nb-outline-distiller`（讨论成稿）、`nb-article-relation`（多篇关系比对） | 放进 `~/.agents/skills/`，并通过 Junction 挂到 `~/.claude/skills/` |
| `binder-template/` | `SOUL.md`、`MEMORY.template.md`、`skills/binder-ops`、`skills/update-log` | 可选：如果用 Orca 配 Binder 管家时参考 |
| `export_system.py` | 导出与隐私检查脚本 | 从本机同步最新规则和 Skill 到本仓库，自动过滤私人文件 |
| `install.ps1` | Windows 安装脚本 | 把 Skill、联接和空库骨架一次装好 |

---

## 快速上手

环境要求：Windows + Python 3.10+ + Git + Obsidian（建议开 Dataview 插件）。

```powershell
# 1. 克隆仓库
git clone https://github.com/branke26/nb-obsidian.git
cd nb-obsidian

# 2. 安装 Skill 与联接，并初始化一个空库（已有库加 -SkipVault）
.\install.ps1 -VaultPath "$env:USERPROFILE\Desktop\Obsidian"

# 3. 跑一遍单测确认脚本正常
python -B -m unittest discover -s "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\evals" -v
```

---

## 常用脚本命令

```powershell
$OPS = "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_ops.py"
$WR  = "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_write.py"

# 本地搜相关的 Treasure 和旧笔记
python -B $OPS recall "过度约束" --top 5

# 手改笔记或规则后，查一遍断链、台账和旧词残留
python -B $OPS sync-check [--term "旧词"]

# 往 !Treasure.md 加一条（自动查重、编号、转义）
python -B $WR treasure-add --type "洞见" --content "**主题** · 核心认识" --context "背景" --related "关联" --ref "[[笔记]]"

# 安全改名或移动（默认只预览，加 --apply 才真正改盘并自动修全库双链）
python -B $WR safe-move --src "00-Inbox/Raw/草稿.md" --dst "20-Areas/THK-认知资产/正式标题.md" [--apply]
```

### 同步更新到 GitHub（不含私人笔记）

```powershell
python -B .\export_system.py
git status
git add .
git commit -m "chore: sync rules and skills"
git push
```
