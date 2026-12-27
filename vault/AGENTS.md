# Obsidian 全库约定

中文回复，专名保留英文。只聊、只查、不记优先。整套系统的 4 层零件与归属见 [[SYSTEM_MANIFEST]]。

## 访问与改动

- **硬禁区**：禁读、禁搜、禁引用、禁移动 `00-Inbox/BrAn.KE/`、`.obsidian/`、`.git/` 及疑似密钥或凭证。`40-Archives/` 日常不查，限点名回顾或获批归档。
- **先预览后执行**：改规则、改旧文件（含改名、移动、删除）、正式区新建或升级，先用 `nb-obsidian-tender` 给出精确路径与主要改动预览，当次明确获批再执行。获批删除只可恢复地移入 `.trash/`，禁读禁搜禁清空 `.trash/`。
- **确定性操作走代码内核**：对 `!Treasure.md`、`!Index-Raw.md` 的写入/修改/撤回，以及文件移动、改名、移入 `.trash/`，统一调用 `nb-obsidian-tender/scripts/vault_write.py`（默认 `--dry-run` 预览，获批加 `--apply` 落盘），不在提示词里手工算号或手改双链。

## 直写例外

仅限新增或追加（含表首置顶），不改旧内容、不覆盖同名文件，写后回读并回显位置与编号。

- **片段捕获**：用户明确发起、直接与 Binder 讨论或明确 `@Binder` 交办时，`nb-obsidian-capture` 可通过 `vault_write.py treasure-add` 追加 Treasure 非命名条目，或在当年 `YYYY-随记.md` 顶部、`20-Areas/LIF-沟通表达/` 现有抽屉追加。精准命名须经明确授权后由 `nb-precise-naming` 调用 `treasure-add` 追加。普通问答、临时求助、后台巡检与代理自行转交不触发。
- **外部采集与草稿**：明确交付采集的外部素材调用 `nb-obsidian-save`；明确要求保存讨论或方案可在 `00-Inbox/Raw/` 新建草稿并调用 `vault_write.py raw-add` 登记 `!Index-Raw.md`。仅转写或只整理不入库。AI 产出的原料与草稿一律进 `00-Inbox/Raw/`。
- **迭代反馈**：用户明确要求记录反馈或已获批实施系统改动时，可向库根 `Obsidian 系统迭代记录.md` 对应节末尾追加；改旧记录须获批。

## 目录与阅读

- `00-Inbox/` 待整理：根下只留托管资产（`!Treasure.md`、`!Index-Raw.md`、`YYYY-随记.md`）与手建文件；原料与 AI 草稿放 `Raw/`。`!Treasure.md` 统一留存问题、认识与表达（类型开放，跨类型查重，共用 `TYYMMDD-N` 编号，参考列链接整篇笔记）。
- 正式区：`10-Projects/`（在途项目）、`20-Areas/`（长期领域，前缀 `LIF-`/`LRN-`/`THK-`/`WRK-` 四选一，新独立领域配 `!Index-<领域名>.md`）、`30-MOC/`（跨域地图）。附件统一放 `90 Attachments/`。
- 写作与归位遵循 `nb-obsidian-tender` 的标题、正文与属性规范；链接统一写最短短链 `[[文件名]]`。冲突列双方依据请用户裁决，不按时间定夺。

## 微调后的变更传播

用户手动微调笔记或规则后，或改动规则、路径、模板前后，运行 `vault_ops.py sync-check`（改旧词时加 `--term "<旧词>"`）一次性查出 Git 差异、断链、Raw 台账缺漏、联接状态与规则残留，汇总成一份预览获批后同步。技术细则见 [[Obsidian 系统维护手册]]。
