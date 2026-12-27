> 维护 [[Obsidian 系统说明|这套知识系统]] 时，先核对本次授权与库根 [[AGENTS]]。系统 4 层成分总览见 [[SYSTEM_MANIFEST]]，变更历史见 [[Obsidian 系统迭代记录]]。

[[#规则与脚本位置|找位置]] · [[#库内托管资产|托管资产]] · [[#确定性 CLI 清单|CLI 清单]] · [[#引用、召回与变更传播|检查与召回]] · [[#Git 与恢复升级|Git 与恢复]]

## 规则与脚本位置

- **库根**：`AGENTS.md`（全局宪法）、`SYSTEM_MANIFEST.md`（成分清单）、`Obsidian 系统说明.md`（使用指南）、`Obsidian 系统维护手册.md`（本页）、`Obsidian 系统迭代记录.md`（版本与反馈）。`CLAUDE.md` 引用 `AGENTS.md`。
- **全局 Skill 真源**：`%USERPROFILE%\.agents\skills\`（`nb-obsidian-save`、`nb-obsidian-capture`、`nb-obsidian-tender`、`nb-precise-naming`）。`%USERPROFILE%\.claude\skills\` 通过同名 Junction 挂载同一份真源。
- **确定性内核**：`%USERPROFILE%\.agents\skills\nb-obsidian-tender\scripts\` 下的 `vault_ops.py`（只读审计/召回/同步检查）与 `vault_write.py`（硬护栏写入）。外部采集脚本在 `nb-obsidian-save/scripts/`，环境见其 `references/local-env.md`。
- **Binder 管家目录（可选插拔）**：`%USERPROFILE%\.orca\bots\binder\` 下 `SOUL.md`（职责）、`MEMORY.md`（仅存个人长期偏好与冻结红线）、`skills/binder-ops/`（交接/复用/巡检）、`skills/update-log/`（旧词扫描 `rule_scan.py`）。`.claude/skills` 与 `.agents/skills` 均为指向 `skills/` 的 Junction。

## 库内托管资产

表头、编号与防复用规则由 `vault_write.py` 和 `assemble.py` 强制执行，禁止手改破坏结构。

| 路径 | 职责与结构 | 核心约束 |
| --- | --- | --- |
| `00-Inbox/!Treasure.md` | 统一收录问题、认识与表达（类型开放，跨类型查重） | 纯 Markdown 六列 `编号 / 类型 / 内容 / 语境 / 关联 / 参考`。每日流水 `TYYMMDD-N`（保留历史 Q/N 号），参考列短链整篇不写章节锚点；撤回当日最大号由脚本维护唯一 `<!-- max-seq -->` 注释防复用 |
| `00-Inbox/!Index-Raw.md` | `00-Inbox/Raw/` 每篇原料与草稿的台账 | 纯 Markdown 四列 `编号 / 文件 / 主题 / 提要`。每日流水 `RYYMMDD-N`，按 `[[文件名]]` 查重；移出或删除当日最大号由脚本维护唯一 `<!-- max-seq -->` 注释防复用 |
| `00-Inbox/YYYY-随记.md` | 手写年度随记 | capture 仅在文件顶部插入，不改写或重排原文，缺文件不新建 |
| `00-Inbox/Raw/` | 外部原料与 AI 草稿/整理稿 | 每篇登记在 `!Index-Raw.md`；`00-Inbox/` 根下不放杂稿 |
| `20-Areas/<领域>/!Index-<领域>.md` | 领域导读（最近更新 Dataview + 全部笔记 Dataview + 两列主题表） | 新独立领域默认配一篇，不写导语与说明句 |
| `90 Attachments/` | 全部附件 | 只放附件，短链引用防断链 |
| `40-Archives/` | 归档封存区 | 日常不查、不自动扫描 |
| `00-Inbox/BrAn.KE/`、`.obsidian/`、`.git/`、`.trash/` | 硬禁区 / 回收站 | 禁读禁搜禁引用；`.trash/` 仅允许 `safe-trash` 获批移入 |

## 确定性 CLI 清单

所有路径参数优先取 `$env:OBSIDIAN_VAULT_PATH`（默认 `%USERPROFILE%\Desktop\Obsidian`）。写操作除直写新增外，**默认 `--dry-run` 只读预览，获批加 `--apply` 才落盘**。

```powershell
$OPS = "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_ops.py"
$WR  = "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_write.py"

# 只读审计、召回与变更传播
python -B $OPS links --json                                      # 全库断链/锚点/Raw台账/导读检查
python -B $OPS impact --target "<相对路径>" --json               # 查单目标反向引用
python -B $OPS diff --state-file "<库外.json>" [--update-snapshot] # 文件变更基线比对
python -B $OPS recall "<主题或问题>" --top 5 --json              # SQLite FTS5 毫秒级召回（索引在库外）
python -B $OPS sync-check [--term "<旧词>"] --json               # Git差异 + 断链 + Raw + 联接 + 旧词扫描

# 硬护栏确定性写入（禁止直接手改托管表或裸删文件）
python -B $WR treasure-add --type "<类型>" --content "..." --context "..." --related "..." --ref "..." [--dry-run]
python -B $WR treasure-update --id "<编号>" [--type ...] [--content ...] [--apply]
python -B $WR treasure-remove --id "<编号>" [--apply]
python -B $WR raw-add --file "<文件名>" --topic "<主题>" --summary "<提要>" [--dry-run]
python -B $WR raw-rename --old-file "<旧名>" --new-file "<新名>" [--apply]
python -B $WR raw-remove --file "<文件名>" [--apply]
python -B $WR safe-move --src "<原相对路径>" --dst "<新相对路径>" [--allow-archive] [--apply]
python -B $WR safe-trash --target "<相对路径>" [--apply]
```

## 引用、召回与变更传播

- **短链规范**：全库统一写最短形式 `[[文件名]]`（仅重名时带目录），保留别名、嵌入 `!`、尺寸与锚点；Obsidian 设置保持「尽可能简短的形式」与「使用 Wiki 链接」。
- **本地召回索引**：`vault_ops.py recall` 默认将 SQLite FTS5 数据库存放在库外 `%USERPROFILE%\.orca\bots\binder\memory\vault-recall.db`，按文件 mtime/size 增量更新，代码层强制排除禁区与 `40-Archives/`。
- **变更传播**：手动微调笔记或规则后执行 `sync-check`；改规则旧词时附加 `--term "<旧词>"` 联动 `rule_scan.py` 全量扫查并核对联接状态。

## Git 与恢复升级

本系统采用 **双仓分离**，不混传私人笔记与系统源码：

1. **私人笔记库（`Obsidian/` 本地 Git）**：根目录 `.gitignore` 硬屏蔽 `00-Inbox/BrAn.KE/`、`.obsidian/`、`.trash/`、临时文件与密钥。日常改动可随时本地 `git commit` 留快照；如需云端备份，仅绑定**私有（Private）**仓库。
2. **共享系统仓（`%USERPROFILE%\Desktop\Branke_Dev\obsidian-system` → GitHub `branke26/obsidian-system`）**：只存放脱敏后的系统骨架文档、空模板、确定性 CLI、核心 Skill 与导出脚本。本机升级规则或 Skill 后，运行：
   ```powershell
   python -B "$env:USERPROFILE\Desktop\Branke_Dev\obsidian-system\export_system.py"
   ```
   核对 `git diff` 无私人信息后 `git commit && git push` 即可同步个人备份与团队共享。
3. **新机恢复与全量验收**：
   - 克隆 `branke26/obsidian-system`，按仓库 `README.md` 放回库根文档、空模板与 `~/.agents/skills/`（用 Junction 挂载到 `~/.claude/skills/`）；如需 Binder 则按脱敏模板建 `SOUL.md` 与 `skills/`（同样建好 `.agents/skills` 与 `.claude/skills` Junction）。
   - 跑通自动化单测与全库健康检查：
   ```powershell
   python -B -m unittest discover -s "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\evals" -v
   python -B "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_ops.py" sync-check --json
   ```
