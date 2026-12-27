# nb-obsidian

一套面向个人与团队的通用 Obsidian + AI 知识库骨架。  
本仓库只包含通用规则、空表模板、确定性 Python CLI、核心 Skill 与脱敏后的 Binder 管家模板——**不含任何具体私人笔记、个人记忆或密钥**。

---

## 设计理念

这套系统不是为了打造一座“分类完美的个人图书馆”，而是围绕一个很朴素的出发点长出来的：**让零散的想法不断积攒复利，让重复的工作越做越快，同时让整个系统始终保持轻盈和清晰。**

### 1. 「宝藏（Treasure）」优先：记下好问题，比立刻找答案更重要
受费曼学习法的启发，这套系统把 **`!Treasure.md`** 当成整个知识库的心脏。  
真正值钱的往往不是收集来的现成答案，而是**当时模糊却卡住你的真问题、刚辨析清的一层概念、一个精准叫法，或一条可以带到别处用的洞察**。当下没有答案没关系，先把这些“宝藏”永久留下来；带着十几个长期问题去看世界、读新资料，未来的某一天，新素材自然会和旧问题撞出联动。

### 2. 用 PARA 给存档降摩擦：先记下来，绝不因为“分类纠结”打断思考
人的想法天生是碎片化的。系统采用 **PARA**（收件箱 / 在途项目 / 长期领域 / 归档）作为物理骨架，唯一目的是**降低存档阻力**：
- 刚冒出来的念头和外部素材，顺手丢进 `00-Inbox/`（随记接碎片，Raw 接原料）；
- 正在推进的事放 `10-Projects/`，跨项目复用的知识放 `20-Areas/`，结束的放进 `40-Archives/`。

一时想不好归哪、或者某篇笔记暂时孤立放着，都完全没关系，不构成心理负担——先把东西接住、把当下的事推进下去更重要。

### 3. 「拆」与「合」反碎片化：独立节点 × 跨文件夹 MOC 思维地图
只囤长文容易沉底，只拆卡片又会碎成一地。这套系统的解法是**先拆后合**：
- **拆**：原始内容照常保留，但里面值得复用的洞察、方法和概念，可以单独拎成独立笔记；
- **合**：当需要系统啃透一个具体课题、概念或事件时，**打破文件夹限制**，围绕明确的目的与深度/广度视角，把散在各处的相关节点织成一张 **MOC 思维地图**。

文件夹只负责“东西不丢”，MOC 负责“长出自己的认知框架”。

### 4. 人掌方向与决策，AI 做执行与加速，全过程透明清晰
在这套人机协作方式里，边界非常明确：**人负责提出真问题、拍板骨架与关键取舍；AI 和确定性脚本负责机械执行、毫秒级召回旧知识，以及在人手动微调后做好“变更传播”善后。**  
在不可逆动作发生前，先完成可逆的思考与预览；既借 AI 把重复工作成倍提速，又保证人对整座知识库始终看得清、控得住。

---

## 系统结构

```mermaid
flowchart TB
    L4["第 4 层：可选智能总控（Binder Bot，可插拔）\n自然语言调度 · 主动 recall 联想 · 变更传播负责人"]
    L3["第 3 层：Skill 能力层（脱离 Bot 可独立运行）\n核心 2 件：nb-obsidian-capture · nb-obsidian-tender\n选配 4 件：save · precise-naming · outline-distiller · article-relation"]
    L2["第 2 层：确定性 Python CLI 内核（单测覆盖）\nvault_ops.py（diff/links/impact/recall/sync-check）· vault_write.py（硬护栏写入）"]
    L1["第 1 层：Obsidian 笔记库 + 本地 Git 时光机\nAGENTS.md · SYSTEM_MANIFEST.md · PARA 目录 · 托管表"]
    L4 --> L3 --> L2 --> L1
```

| 目录 | 包含内容 | 用途 |
| --- | --- | --- |
| `vault/` | `AGENTS.md`、`CLAUDE.md`、`SYSTEM_MANIFEST.md`、`.gitignore` | 放进你的 Obsidian 库根目录，作为极简全局规则真源（SSOT） |
| `templates/` | 空 `!Treasure.md`、`!Index-Raw.md`、`!Index-领域模板.md`、`YYYY-随记.md` | 新建知识库时的初始托管资产模板 |
| `skills/` | **核心 2 件**：`nb-obsidian-capture`（记）、`nb-obsidian-tender`（理）<br>**选配 4 件**：`nb-obsidian-save`（采集）、`nb-precise-naming`（找精准词）、`nb-outline-distiller`（讨论成稿）、`nb-article-relation`（多篇关系分析） | 放入 `~/.agents/skills/`，并通过 Junction 挂载到 `~/.claude/skills/` |
| `binder-template/` | `SOUL.md`、`MEMORY.template.md`、`skills/binder-ops`、`skills/update-log` | 可选：在 Orca 中配置 Binder 私人知识管家时使用 |
| `export_system.py` | 脱敏导出与隐私审计脚本 | 维护者从本机同步最新规则与 Skill 到本仓库并校验零隐私泄露 |
| `install.ps1` | Windows 一键初始化脚本 | 团队成员快速安装 Skill、建 Junction 与拷贝库骨架 |

---

## 快速上手（团队成员 / 新电脑）

前置要求：Windows + Python 3.10+ + Git + Obsidian（推荐启用 Dataview 插件）。

```powershell
# 1. 克隆本仓库
git clone https://github.com/branke26/nb-obsidian.git
cd nb-obsidian

# 2. 一键安装 Skill 与联接，并初始化一个干净的 Obsidian 库（已有库请加 -SkipVault）
.\install.ps1 -VaultPath "$env:USERPROFILE\Desktop\Obsidian"

# 3. 跑通自动化单元测试验证环境
python -B -m unittest discover -s "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\evals" -v
```

---

## 常用维护命令

```powershell
$OPS = "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_ops.py"
$WR  = "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_write.py"

# 毫秒级召回相关 Treasure 与旧笔记
python -B $OPS recall "过度约束" --top 5

# 手动微调笔记或规则后的变更传播检查
python -B $OPS sync-check [--term "旧词"]

# 确定性写入 Treasure（自动查重、取号、转义、回读校验）
python -B $WR treasure-add --type "洞见" --content "**主题** · 核心认识" --context "背景" --related "关联" --ref "[[笔记]]"

# 安全归位或改名（默认预览，加 --apply 落盘并自动修正全库短链与 Raw 台账）
python -B $WR safe-move --src "00-Inbox/Raw/草稿.md" --dst "20-Areas/THK-认知资产/正式标题.md" [--apply]
```

### 维护者同步到 GitHub（不含私人笔记）

```powershell
python -B .\export_system.py
git status
git add .
git commit -m "chore: sync rules and skills"
git push
```
