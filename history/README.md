# 建库记录和历次录入资料

[恢复索引](RECOVERY-INDEX.json)提供来源提交、原件校验与缺口。此目录供溯源和历史复核。当前口播流程由仓库根目录的 [KNOWLEDGE-REGISTRY.json](../KNOWLEDGE-REGISTRY.json) 管理。

| 快照 | 原提交 | 已复验的清单资产 | 内容 |
| --- | --- | ---: | --- |
| [v1.3-initial](v1.3-initial/) | `665916a` | 64 | 首次建库上传，含建库文档、资产目录和校验器 |
| [v1.4.1](v1.4.1/) | `4d4554a` | 76 | v1.4.1 固定登记后的完整根目录知识库 |
| [v2.2.0](v2.2.0/assets/kb-snapshot/) | `09803b0` | 104 | v2.2.0 历史选题重构及其复核记录 |
| [v2.3.0](v2.3.0/assets/kb-snapshot/) | `0917c3c` | 110 | 移除前的完整 v2.3.0 快照 |

- [最初上传与接入说明](v1.3-initial/docs/上传与接入.md) · [最初资产目录](v1.3-initial/docs/资产目录.md) · [原始校验器](v1.3-initial/tools/verify_assets.py)
- [原始来源登记](v2.3.0/assets/kb-snapshot/sources/source-index.jsonl) · [录入资料 1005 条](v2.3.0/assets/kb-snapshot/sources/imported-records.jsonl) · [录入去向 805 条](v2.3.0/assets/kb-snapshot/sources/import-mapping.jsonl)。去向表覆盖其中的工作簿来源行。
- [v2.3.0 获准手册与样表](v2.3.0/assets/kb-snapshot/sources/approved/) · [插画来源审计](v2.3.0/assets/kb-snapshot/domains/illustration/source-audit-20261118.json) · [历次原件哈希](RECOVERY-INDEX.json)
- [v3.1.0 留存的六件原件](v3.1.0/standards/20261118/originals/) · [六件原件清单](v3.1.0/standards/20261118/source-manifest.json) · [原件工作簿逐单元格](v3.1.0/standards/20261118/workbook-all-cells.json)
- [v2.3.0 建清单、检索和反馈工具](v2.3.0/scripts/) · [旧接入协议](v2.3.0/references/github-and-memory.md)。这些脚本与路径来自原始历史提交。

## 仍有缺口的上传原件

| 历史登记 | 现有证据 |
| --- | --- |
| 视频号独立资产库_v1.xlsx | sources/imported-records.jsonl（按 source_file、source_sheet、source_row 筛选） |
| 口播稿引擎_知识库与模板_完整打包(1).zip | sources/imported-records.jsonl（旧包记录保留来源） |
| 06 输出表格样式（示例模版）.xlsx | sources/approved/examples-v4.xlsx 是另一份获准样表 |
| 抖音与短视频-双平台核心逻辑与推荐机制(1).pdf | sources/platform-guide-pdf-extracted.txt |
| 小红书独立资产库_v1.xlsx | sources/imported-records.jsonl（按 source_file、source_sheet、source_row 筛选） |
| v2.3.0 插画选题/案例审计引用的工作簿 | 保留 v2.3.0 案例表、全量引用和来源审计；同时保留后来版本的可验证工作簿 |

同批材料的不同版本按原始哈希区分。历史候选、隔离记录和已获准编辑样例保留原标签。
