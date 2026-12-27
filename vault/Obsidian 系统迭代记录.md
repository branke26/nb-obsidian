> 这里收集使用 Obsidian、Binder 和三个 Skill 时遇到的具体问题。系统分工见 [[Obsidian 系统说明]]，恢复步骤见 [[Obsidian 系统维护手册#备份、恢复与升级]]。

## 版本记录

### v1.1.0 · 2026-12-24 · Binder 职责卡、系统说明重写与 Raw 编号

- **Binder 职责**　`SOUL.md` 回归职责卡，操作细节移入 `skills/binder-ops/SKILL.md`。普通问答直接回答，查库、记录、改旧文分开判断；话题收束时主动捕获可复用片段；跨窗口委托按目标组合 Skill。新增 `skills/update-log`，比对规则文件快照并按旧词扫描规则面。
- **系统文档**　《Obsidian 系统说明》重写为常用入口与操作、文件夹的分工、一篇正文的多个入口、系统整体架构与职责分工、系统文档与更新五节，补充架构图与知识复用实例。技术维护拆入《Obsidian 系统维护手册》。库根 `AGENTS.md` 精简至约 1360 字符，保留权限、直写例外、目录与系统同步规则。
- **索引与编号**　Raw 索引首列改用含登记日的 `RYYMMDD-序号`，取消日期列，序号以 `max-seq` 高水位不复用；`!Treasure.md` 合并问题与精准命名（Q/N 编号）；思考捕获改写入当年 `YYYY-随记.md` 顶部；索引去掉顶部说明句、改为纯 Markdown 表格；活动区链接统一为短链。
- **采集与整理**　`00-Inbox/` 根只留库内托管资产与主人手建文件，AI 新建或写入的笔记一律进 `Raw/` 并登记。`nb-obsidian-tender` 重构预览分级、plan/apply 基线协议、撤回与归位；`nb-obsidian-capture` 改为对象落点表与写入回显；`nb-precise-naming` 范围扩到领域术语、概念重定义、对比锚词与自造精准词，先记入 `!Treasure.md` 再归位；`nb-obsidian-save` 同步 Raw 登记。
- **验收**　tender 11 项测试通过；全库链接无断链与断锚点；Raw 登记齐全；旧词扫描仅迭代记录历史行命中。

### v1.0.1 · 2026-12-23 · Binder 按需调用历史知识

**用户反馈**　1 次，1 个问题

- 2026-12-23 · Binder · 我发现每个新问题或任务都被要求先查历史问题。希望按当前需要主动联想，普通提问也能直接回答。

**处理结果**　普通提问直接回答。明确要求回顾时按范围核实，旧经验有助于当前判断时主动检索。保存问题时仍先查重，沿用已有编号。

**审校发现**　以下四项来自规则审查，单独列出。

- 回答形式按任务选择，引用旧知识时附出处，巡检报告说明影响和依据。
- 对话按复用价值沉淀，临时问答和过程确认留在对话里。
- 单次纠正只用于当前任务。明确的长期偏好，或跨任务重复且适用范围清楚的取舍，才进入长期记忆。
- 巡检沿具体证据选择关联方向，遇到值得提醒的联系再报告。

### v1.0.0 · 2026-12-23

- **目录与规则**　12 个领域目录整合为 8 个，统一单前缀命名。库根规则集中到 `AGENTS.md`，领域导读保留手写内容，由 Dataview 补充遗漏和最近更新。
- **采集与整理**　5 个 Skill 收拢为 save、capture 和 tender。移除标题长度分档与正文节奏配额，归入 Areas 前先核对标题。补齐改名短链、索引范围与目录查询的验收。
- **问题与复用**　原有 5 条问题保留原编号，改成可引用的段落。问题可以独立留存、附短答或链接到已有章节。Binder 开始新任务时主动检索相关旧问题。
- **系统维护**　库根增加系统说明和这份迭代记录，Binder 负责收集反馈和按需汇总。重大升级后封存独立版本。

## 未发布变更

<!-- 每次更新后追加一行，写清日期、对象和改动。版本封存时归并进对应的版本条目。外部改动在发现时补记。 -->

- 2026-12-24 · SOUL.md、库根 AGENTS.md、nb-obsidian-capture、nb-obsidian-save、binder-ops、系统维护手册 · 技能指引改为工具式：按任务与描述选定 Skill 后直接调用，补任务到 Skill 的路由与 capture/save 边界，去掉「使用 Skill 前读 SKILL.md」和路径式按文件执行的写法。
- 2026-12-24 · nb-obsidian-capture · 思考捕获不再强制三栏模板：只有确实存在「之前模糊」时才写该栏，成型判断直接记日期标题和原话。
- 2026-12-24 · 系统维护手册、系统说明、nb-obsidian-capture、nb-obsidian-tender、nb-precise-naming、nb-obsidian-save · 索引编号改为按登记日流水：`RYYMMDD-N`、`Q/NYYMMDD-N` 的序号为当天第几条，每天从 1 起，旧号与旧行保留；删当天最大号时由 tender 记当日 `max-seq` 高水位防同日复用，两张表原有全局 `max-seq` 注释已移除。
- 2026-12-24 · nb-obsidian-capture · 思考捕获的日期标题只写日期，不再使用摘要式锚点或可引用标题。
- 2026-12-24 · nb-obsidian-tender ·「笔记属性」的 `status` 增加「待学习、待研究」两个值，供带学习或研究意图的材料使用；系统说明与维护手册未涉及属性取值，无需同步。
- 2026-12-24 · SOUL.md、nb-obsidian-tender · 位置判断也先走 tender：SOUL「技能使用」新增一条，涉及笔记放哪、归位、移动、改名、改状态或属性、引用核对时，先按 nb-obsidian-tender 只读核对再回答；tender 的 description 补对应触发词。系统说明与维护手册已覆盖归位与引用的 tender 分工，无需同步。
- 2026-12-25 · nb-obsidian-tender、nb-outline-distiller、系统说明 · 标题按正文拟写，有明确答案就写进标题。检查主谓关系、动宾搭配和修饰范围，删去不影响原意和通顺的词。移除标题开头的字数与邻篇辨识要求，保留内容查重与文件名冲突检查。
- 2026-12-25 · nb-obsidian-tender · 外部改动补记，实际改动时间未知。归位时从正文的作业对象与工序判断去向，列出 2～4 篇邻篇。有明确推荐时直接给出完整预览，Inbox 改题和归位合并确认。系统说明已涵盖按用途归位、核对邻篇与写前预览，维护手册的目录及登记规则不变。
- 2026-12-25 · nb-obsidian-tender、系统维护手册 · 笔记属性的 `source` 取消六选一，按实际主要来源如实记录并支持多来源并列（只来自抖音仍写 `抖音`，作者写 `author`）；第四步核验按改动分级（直写不跑全库，内容改动只跑一次 `diff`，路径或引用改动保留完整链路），同一任务只汇报一次；`Raw/` 新建草稿落盘后给出建议位置与归位预览；维护手册验收基线一句同步收窄。系统说明不涉及属性取值与核验分级，无需同步。
- 2026-12-25 · Treasure、Binder（SOUL、MEMORY、binder-ops）、capture、precise-naming、tender、库根 AGENTS、系统说明与维护手册 · 问题、澄清、洞见、命名四类共用 T 号，保留旧号。第三列改为「值得留下的」，第五列改为「何时用得上」。成篇后独立判断是否留入口，后续按情境找回。N261225-1 改为洞见。8 条记录与链接保留，核对了 10 项规则，内存试算通过同日取号、撤下最大号防复用和跨日重置。Binder 以 skills 下的 binder-ops 为准，核对时发现运行目录的同名副本尚未刷新。
- 2026-12-27 · 系统说明、系统维护手册、nb-obsidian-tender · 领域 `!Index-*` 模板改为「最近更新 → 内容列表（Dataview 列出本领域全部笔记，含已入主题）→ 主题浏览表格（两列纯链接，子主题写成主主题 / 子主题）」，删除导语与链接说明句，保留必要 callout；系统说明的导读描述与失效的独立站锚点链接、维护手册的资产表说明同步更新。
- 2026-12-27 · Binder MEMORY.md · 主人明确：`00-Inbox/!Treasure.md` 与 `00-Inbox/!Index-Raw.md` 不动，以后别搞。
- 2026-12-27 · Binder MEMORY.md · 领域 `!Index-*` 的 12-23 旧偏好按新模板更新：顶部最近更新与全部笔记内容列表（Dataview），底部主题浏览两列纯链接表格；不写导语和链接说明句，必要提示可留 callout。
- 2026-12-27 · Treasure、nb-obsidian-capture、nb-obsidian-tender、nb-precise-naming、binder-ops、系统说明、系统维护手册 · 按 12-25 确认的方案把 `00-Inbox/!Treasure.md` 表头改为两字六列：编号｜类型｜内容｜语境｜关联｜参考。「内容」写具体的问题、澄清、洞见或命名，「语境」保留当时的原话、背景和起因，「关联」写能联想到的知识、概念、现象、问题和领域（可含尚无笔记的概念），「参考」写关联笔记、章节和原始出处。现有记录、编号、原文和链接保留，只改表头；capture、precise-naming、tender、binder-ops 的列名与写法同步，系统说明与维护手册同步。
- 2026-12-27 · 00-Inbox/!Treasure.md、库根 AGENTS.md、Obsidian 系统说明、nb-obsidian-capture、nb-obsidian-tender、nb-precise-naming、binder-ops、Binder MEMORY · Treasure 的「参考」统一改为整篇笔记短链 `[[笔记]]`，不写 `#章节` 锚点；现有 7 条带章节锚点的记录去掉锚点、其余内容不变。capture、tender、precise-naming、binder-ops、系统说明同步；Binder MEMORY 已先行同步（含“变更传播”）。
- 2026-12-27 · Treasure、库根 AGENTS、系统说明与维护手册、Binder（SOUL、MEMORY、binder-ops）、capture、tender、precise-naming · 类型开放，增加常用类型「概念」。按主要收获归类，跨类型查重，各类型共用 T 号，调整旧条目保留编号。概念与命名统一留在 Treasure，存词仍须明确授权。经本次授权追加 T261227-2 过拟合、T261227-3 过度约束、T261227-4 横向创造 / 纵向拓写。认知资产导读和两处原文入口指向 Treasure，保留旧记录和完整原文。
- 2026-12-27 · 认知资产、Treasure、系统维护手册 · 将 `过拟合.md` 和 `过度约束.md` 从 `20-Areas/THK-认知资产/概念库/` 上移到 `20-Areas/THK-认知资产/`，文末改为返回领域导读。Treasure 的 T261227-2、T261227-3 与导读、正文互链仍使用原短链。两篇原文保留，专用索引 `!Index-概念库.md` 和空目录已移入系统回收站。维护手册撤下旧入口登记，系统说明已涵盖按主题存放长文的做法。
- 2026-12-28 · 全系统架构优化（CLI 内核、recall/sync-check、单一真源瘦身与 Git 双仓） · ① 修复 `nb-obsidian-save/scripts/assemble.py` 兼容多条历史 `max-seq` 注释，清理 `!Index-Raw.md` 过期的 `R261225-3` 注释；② 将 `binder/.agents/skills` 旧复制目录改为指向 `binder/skills` 的 Junction；③ 新增确定性写入内核 `vault_write.py`（Treasure/Raw 增改删、`safe-move` 自动修短链、`safe-trash` 硬边界，默认预览）与自动化单测；④ `vault_ops.py` 新增 SQLite FTS5 本地 `recall` 毫秒召回与 `sync-check` 微调变更传播检查；⑤ 新增库根 `SYSTEM_MANIFEST.md` 成分图谱，瘦身 `AGENTS.md`、说明、手册、Binder 规则与 4 个 Skill 至单一真源，日常版本追踪移交 Git（退掉 `check.py` 哈希记账，保留 `rule_scan.py`）；⑥ 初始化库内本地 Git 时光机（严格 `.gitignore` 屏蔽禁区），搭建脱敏可共享系统仓 `Branke_Dev/obsidian-system` 并同步 GitHub。

## 待调整

<!-- 每个实际事件在末尾追加一行。格式为「- YYYY-MM-DD · 模块 · 场景、遇到的情况和期望」，一句话足够。相同事件的追问合并，不同时间再次发生各记一条。评估时按模块归类，分别统计事件次数和去重后的问题数。验收后再按批准范围归入完成版本。 -->
