---
name: nb-obsidian-tender
description: 在 Obsidian 查找和对照已有笔记、基于库内材料起草正式笔记、消化 Inbox、修改或撤回旧捕获、合并迁移、维护导读、归档及核验引用时使用。先只读，提出分项预览，当次获批后执行。判断笔记存哪、放哪、归位、移动、改名或改状态时也先用本 Skill 只读核对。
---

# 整理已有材料与正式笔记

用于查库对照、起草正式笔记、消化 `00-Inbox/Raw/`、判断合并与去向、修改/撤回旧捕获、迁移目录、维护领域导读与核验引用。

全局边界与直写例外以库根 `AGENTS.md` 为准；托管表规范与完整 CLI 清单以 `Obsidian 系统维护手册.md` 为准。外部采集交 `nb-obsidian-save`，Treasure 非命名直写追加交 `nb-obsidian-capture`，精准命名交 `nb-precise-naming`。

## 第一步　只读核对

库根优先取 `$env:OBSIDIAN_VAULT_PATH`，缺省 `%USERPROFILE%\Desktop\Obsidian`。严守库根硬禁区（`vault_ops.py` / `vault_write.py` 已在代码层硬拦截）。

- **快速定位**：主题检索优先跑 `vault_ops.py recall "<主题>" --top 5 --json`；单点问题读最相关的 1–3 篇正文；判断合并或归位进 `20-Areas/` 时必须**全文通读待处理正文与目标目录邻篇**。
- 需求模糊时给有依据的方向与局部小样，回答引导问题不构成写入授权。

## 第二步　核心判断标准

### 1. 定去向与邻篇参考（去锚定审题）
- 先不沿用 `Raw/` 原文件名或原题，通读正文后从**具体作业对象与核心工序**反推所属领域，再核对候选目录实存邻篇。
- 回复列出推荐目录的 **2–4 篇实存邻篇**；若「具体作业领域」与「外层方法维度」竞争，给 1 个主推 + 1 个备选及各自邻篇供一轮拍板。新建空白领域按 `LIF-/LRN-/THK-/WRK-` 前缀定名并注明「尚无邻篇参考」。
- 去向未定的草稿可按库根直写授权落 `00-Inbox/Raw/` 并调 `vault_write.py raw-add` 登记，同一条回复直接附建议位置、建议标题与归位预览（注明「尚未移动，确认后归位」）。

### 2. 进 `20-Areas/` 前审题与原子归位
- 若原题只写抽象方法词、漏掉正文具体对象，直接提出改题建议。
- **原子工作单元**：文件仍在 `00-Inbox/`（含 `Raw/`）且对话目标含存哪或归位时，中途改题或改目录只刷新**同一份统一归位预览**（改题 + 移动 + `!Index-Raw.md` 移除 + 入链更新），**不拆成「先在 Raw 原地改名，再移入正式区」两步**（明确要求留 Raw 除外）。已在正式区只要求改题时，单独出改名预览。

### 3. 判断两篇能否合并（三比原则）
1. **比对象**：是否讲同一概念/问题（标题相似只触发比较）。
2. **比粒度**：平级概念、父子主题、总览与细节各自独立，互链即可。
3. **比语境**：适用对象、前提与判断相容才可合并并保留来源；互斥语境分别保留；同前提冲突列双方依据请用户裁决，不按时间定夺。合并与原件去向分别确认。

### 4. 维护领域导读与短链
- 新独立领域默认配 `!Index-<领域名>.md`，结构固定为「最近更新（Dataview 5 篇）」「内容列表（Dataview 列出本领域全部非索引笔记）」「主题浏览（两列纯链接表 `| 主题 | 笔记 |`，子主题写 `主主题 / 子主题`）」。不写导语与说明句，必要提示可留 callout。
- 全库统一最短短链 `[[文件名]]`（仅重名时保留路径），保留 `|别名`、`\|`、`!` 与 `#锚点`。仅在用户明确要求时修改 `30-MOC/`。

```dataview
TABLE WITHOUT ID file.link AS "笔记", dateformat(file.mtime, "yyyy-MM-dd HH:mm") AS "修改时间"
WHERE startswith(file.path, this.file.folder + "/") AND file.path != this.file.path
SORT file.mtime DESC, file.name ASC
LIMIT 5
```

```dataview
LIST
WHERE startswith(file.path, this.file.folder + "/")
  AND !startswith(file.name, "!Index-")
SORT file.mtime DESC
```

## 第三步　统一预览（只读预览不二次征询）

预览本身只读。当用户问「存哪／归位／帮想标题」且已有明确主推去向时，**本轮直接给出完整预览**，不先问「需要出预览吗」。

| 动作 | 预览要求 | 对应确定性命令（预览省略 `--apply`） |
| --- | --- | --- |
| 正式区新建（含正文全文） | 路径、查重/冲突、标题与属性、全文 | 获批后写入；从 Raw 归位优先直接 `safe-move` |
| 改正式笔记正文/属性 | 变动段落与属性前后对照，不抄未改部分 | 获批后定向编辑 |
| 改/撤回 Treasure 或 Raw 登记 | 先跑 CLI 预览，展示编号、变动格、文本提及与 `max-seq` 处理 | `vault_write.py treasure-update / treasure-remove / raw-rename / raw-remove` |
| 改名、移动、归位、迁移 | 先跑 `safe-move` 预览，展示精确路径、全部受影响短链改写与 Raw 同步 | `vault_write.py safe-move --src ... --dst ...` |
| 删除、撤回旧捕获 | 单独列出、与改文分别授权；展示入链/引用与 `.trash/` 去向 | `vault_write.py safe-trash --target ...`（随记/表达抽屉定向删指定节） |

## 第四步　执行与分级验收

**禁止手改 `!Treasure.md` / `!Index-Raw.md` 的编号与 `max-seq` 注释，禁止裸删文件**——全部通过 `vault_write.py`（获批后加 `--apply`）落盘，脚本自动完成原子写入、短链改写、Raw 台账同步与 `max-seq` 保护。

```powershell
$OPS = "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_ops.py"
$WR  = "$env:USERPROFILE\.agents\skills\nb-obsidian-tender\scripts\vault_write.py"
```

- **直写新增**（Raw 新建登记、capture/naming 追加）：不跑全库 `diff`/`links`，凭脚本返回 JSON 回读回显位置、编号与内容。
- **纯正文/单元格修改**（不改路径与双链）：改前用 `$state` 留基线（库外 `.json`），获批后动笔前跑 `diff` 防漂移，改后跑一次 `diff` 确认改动与获批范围一致。
- **路径、引用或删除改动**：预览阶段跑 `safe-move` / `safe-trash`（默认 `--dry-run`），获批后加 `--apply` 执行（脚本内置 `post_check` 自动核验 `broken_links`/`broken_anchors`/`raw_index`）；若还含手改链接则补跑 `vault_ops.py links --json`。同一任务只在结束时合并汇报一次。

## 标题、正文与属性规范

- **标题**：自然陈述句，先写对象或场景，再写具体判断、动作或边界；正文有明确答案就写进标题；删词不影响原意和通顺就删，不凑字数。不用问句、感叹、营销/公文套话及 `-抖音文案` 等来源尾巴（原题按需进 `aliases`）。
- **正文**：首行不重复文件名作一级标题。保留原话、第一人称、判断、适用条件与不确定性；外部观点标出处，不添原文没有的事实。
- **属性**（按需选用，原创常青笔记可无属性；不写 `summary`、`title` 或文件系统时间）：
  - `aliases`：列表，旧题/简称/英文名
  - `source`：按实际主要来源如实写，多来源顿号并列（如「漫剧、对话」）；只来自抖音写 `抖音`；作者写 `author`，URL 放正文
  - `author`：仅记可核实原作者
  - `status`：`外部观点`、`整理中`、`待验证`、`已验证`；排障可用 `待解决`/`已解决`；学习研究可用 `待学习`/`待研究`
  - `type`：`概念`、`方法`、`复盘`、`方案`、`参考`
  - `tags`：跨领域共同主题，不重复文件夹名
  - `date`：仅记事件/复盘/排障发生日 `YYYY-MM-DD`
