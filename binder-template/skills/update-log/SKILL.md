---
name: update-log
description: 改规则、路径、模板或术语时的变更传播辅助：用 rule_scan.py 扫描全系统规则副本残留，并核对 Binder 技能联接健康。日常问答与普通笔记操作跳过，版本历史由 Git 承担。
---

# 规则变更传播扫描

日常版本记录与外部微调感知已移交 **Git** 与 `vault_ops.py sync-check`，不再运行旧版哈希快照记账（`check.py` 与 `update-baseline.json` 已停用归档）。

## 何时运行

- 修改了规则、目录名、托管表字段、流程术语或路径的前后，运行 `rule_scan.py`（或直接运行 `vault_ops.py sync-check --term "<旧词>"`）。
- 日常问答、只读查库、普通写笔记均无需运行。

## 命令

```powershell
python -B "$env:USERPROFILE\.orca\bots\binder\skills\update-log\rule_scan.py" --term "<旧词或旧路径>" [--term "<另一个>"] [--json]
```

## 扫描范围（动态发现，不写死单文件）

- 库根 `*.md`（`$OBSIDIAN_VAULT_PATH`）
- Binder 根目录 `*.md` 与 `skills/` 全目录（并核对 `.agents/skills`、`.claude/skills` 是否为 Junction，发现非联接旧副本直接告警）
- 规则文档提到的全部 `nb-*` Skill 以及 `~/.agents/skills/nb-obsidian-*` 全目录

改动前扫出所有命中放进同一份预览一起改；改后重扫，除 `Obsidian 系统迭代记录.md` 历史行外应无残留（退出码 1 表示有命中）。
