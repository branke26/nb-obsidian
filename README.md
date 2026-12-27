# Obsidian AI 知识管理系统（Obsidian System）

一套**人机共读、确定性代码兜底、可插拔 Bot 总控**的个人与团队 Obsidian 知识管理骨架。  
本仓库仅包含系统规则、架构清单、空表模板、确定性 CLI 脚本、核心 Skill 与脱敏后的 Binder 模板——**不含任何私人笔记、个人记忆或密钥**。

---

## 30 秒看懂系统成分

```mermaid
flowchart TB
    L4["第 4 层：可选智能总控（Binder Bot，可插拔）\n自然语言调度 · 主动 recall 联想 · 微调 sync-check 兜底"]
    L3["第 3 层：4 个薄 Skill（脱离 Bot 可独立运行）\nnb-obsidian-save · nb-obsidian-capture · nb-precise-naming · nb-obsidian-tender"]
    L2["第 2 层：确定性 Python CLI 内核（单测覆盖）\nvault_ops.py（diff/links/impact/recall/sync-check）· vault_write.py（硬护栏写入）"]
    L1["第 1 层：Obsidian 笔记库 + 本地 Git 时光机\nAGENTS.md · 00-Inbox / 10-Projects / 20-Areas / 30-MOC · 托管表"]
    L4 --> L3 --> L2 --> L1
```

| 目录 | 包含内容 | 用途 |
| --- | --- | --- |
| `vault/` | `AGENTS.md`、`SYSTEM_MANIFEST.md`、`Obsidian 系统说明.md`、`Obsidian 系统维护手册.md`、`Obsidian 系统迭代记录.md`、`.gitignore` | 放进你的 Obsidian 库根目录，作为全局规则真源（SSOT） |
| `templates/` | 空 `!Treasure.md`、`!Index-Raw.md`、`!Index-领域模板.md`、`YYYY-随记.md` | 新建知识库时的初始托管资产模板 |
| `skills/` | `nb-obsidian-tender`、`nb-obsidian-capture`、`nb-obsidian-save`、`nb-precise-naming` | 放入 `~/.agents/skills/`，并通过 Junction 挂载到 `~/.claude/skills/` |
| `binder-template/` | `SOUL.md`、`MEMORY.template.md`、`skills/binder-ops`、`skills/update-log` | 可选：在 Orca 中配置 Binder 私人知识管家时使用 |
| `export_system.py` | 脱敏导出与隐私审计脚本 | 维护者从本机同步最新规则与 Skill 到本仓库并校验零隐私泄露 |
| `install.ps1` | Windows 一键初始化脚本 | 团队成员快速安装 Skill、建 Junction 与拷贝库骨架 |

---

## 核心设计原则

1. **确定性逻辑下沉到代码，判断力留给 AI**：编号递增（`TYYMMDD-N` / `RYYMMDD-N`）、`max-seq` 防复用、管道符转义、禁区硬拦截、移动自动修短链、安全移入 `.trash/` 全部由 `vault_write.py` 执行（默认 `--dry-run` 预览，获批加 `--apply` 落盘）。
2. **单一事实来源（SSOT）**：全局宪法在 `AGENTS.md`，技术规范在 `Obsidian 系统维护手册.md`，成分图谱在 `SYSTEM_MANIFEST.md`，规则不跨文件重复抄写。
3. **微调变更传播（`sync-check`）**：手改笔记或规则后，运行 `vault_ops.py sync-check` 结合本地 Git 差异、全库链接审计、联接检查与旧词扫描，一键列出所有需联动的修改。
4. **本地毫秒级召回（`recall`）**：基于 Python 标准库 SQLite FTS5 + 中文双字切分，索引存于库外，零外部依赖，50ms 召回相关 Treasure 与旧正文。
5. **Bot 可插拔**：底层 CLI 与 4 个 Skill 可在 Claude Code / Codex / Antigravity 中脱离 Binder 独立运行；Binder 只是可选的智能总控层。

---

## 快速上手（团队成员 / 新电脑）

前置要求：Windows + Python 3.10+ + Git + Obsidian（推荐启用 Dataview 插件）。

```powershell
# 1. 克隆本仓库
git clone https://github.com/branke26/obsidian-system.git
cd obsidian-system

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
git commit -m "chore: sync system rules and skills"
git push
```
