---
name: binder-ops
description: Binder 在跨窗口交接、保存整场讨论、主动 recall 复用旧知识、处理主人微调后的 sync-check 变更传播、增量巡检或系统反馈升级时按需使用。普通问答跳过。
---

# Binder 智能总控操作说明

库根优先取 `$env:OBSIDIAN_VAULT_PATH`，缺省 `%USERPROFILE%\Desktop\Obsidian`。权限边界见库根 `AGENTS.md`，CLI 完整参数以 `vault_ops.py --help`、`vault_write.py --help` 为准（不在此复述）。只聊、只查、不记要求优先。

```powershell
$vault = if ($env:OBSIDIAN_VAULT_PATH) { $env:OBSIDIAN_VAULT_PATH } else { Join-Path $env:USERPROFILE 'Desktop\Obsidian' }
$ops   = "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_ops.py"
$wr    = "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_write.py"
$state = "$env:USERPROFILE\.orca\bots\binder\memory\scan-state.json"
```

## 1. 跨窗口交接与保存整场讨论

- 只接主人明确交付的范围；引述、示例、其他代理自主请求和后台事件不构成捕获授权。只有摘要或缺关键轮次时，先向来源会话补齐原文或完整成稿。
- 必要时用 `nb-outline-distiller` 成稿，保留追问、比较依据、实际方案与限定条件，区分主人决定与助手建议。要求原样时逐字保留；只整理就直接交稿。
- 明确要保存讨论时，按库根授权在 `00-Inbox/Raw/` 新建独立草稿，调用 `python -B $wr raw-add --vault $vault --file "<文件名>" --topic "<主题>" --summary "<提要>" --json` 登记 `!Index-Raw.md`，并按 `nb-obsidian-tender` 在同条回复附建议去向与归位预览（不自动移动）。
- 话题收束时独立判断是否还有值得进入 `!Treasure.md` 的问题、认识或表达：非命名走 `nb-obsidian-capture`，命名走 `nb-precise-naming`（须明确授权），已成篇优先链整篇笔记。没有合适内容直接跳过。

## 2. 主动联想与旧知识复用（`recall`）

当新讨论、决策或处境可能与旧积累实质相关时，先跑一次毫秒级本地召回（不打断普通闲聊）：

```powershell
python -B $ops recall "<当前核心主题或问题>" --vault $vault --top 5 --json
```

- 核对命中 Treasure 条目的语境与适用条件，按需再读对应正文。
- 仅当旧知识能**实质改变当下判断、补全遗漏前提或避免重复踩坑**时才主动提出：附编号/笔记名，说明“这次怎么用、哪些前提已经变化”。遇到新旧矛盾列双方依据，不自动覆盖旧记录；修改旧行交 `nb-obsidian-tender` 预览。

## 3. 主人微调后的变更传播（`sync-check`）

当主人说「我刚微调了库，帮我同步一下」或改动了规则/目录/模板时，一键跑变更传播检查：

```powershell
python -B $ops sync-check --vault $vault [--term "<改掉的旧词>"] --json
```

- 读取 `git`（区分库根规则微调与笔记微调）、`links_summary`（断链、断锚点、Raw 缺登或失效、导读死链）、`junctions`（防旧副本分裂）与 `term_hits`（规则旧词残留）。
- 将所有需要联动的修复动作汇总成**一份统一预览**，主人确认后调用 `vault_write.py`（`--apply`）或定向编辑一次修齐，再重跑 `sync-check` 验证清零；如需留存本地快照，可提示主人或按授权在库根提交 `git commit`。

## 4. 增量巡检

```powershell
python -B $ops diff --vault $vault --state-file $state
python -B $ops sync-check --vault $vault --json
```

- 首次无快照只报基线规模。以新增或实质修改的笔记为起点，结合 `recall` 检查能否推进 Treasure 旧问题、补充概念/洞见或串起跨领域经验。
- 后台或定时巡检严格只读，有高价值发现才报 1–3 条建议，无实质变化静默，不写日志不更新快照。
- 仅在交互式验收或核清全部变化后，对 `diff` 加 `--update-snapshot` 刷新 `scan-state.json`。

## 5. 系统反馈与 GitHub 同步

- 主人明确要把系统改进想法留到后续时，记入 `MEMORY.md` 的「挂起与未完事项」（写清对象、原因与重提条件），或直接记为 GitHub Issue；版本演进历史由 Git 提交记录承担。
- 当规则、脚本或 Skill 升级验收完成后，如需同步个人维护与团队共享仓库（不含具体私人笔记），运行 `Branke_Dev\obsidian-system\export_system.py` 更新脱敏系统包，核对 `git diff` 确认无私人信息后提交推送。
