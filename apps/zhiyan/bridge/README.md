# 知演工作台与口播稿引擎的交接

打开工作台选择业务赛道、单次平台和目标受众，诊断后从内容交付下载任务 ZIP。把任务 ZIP 附到同一 [口播稿引擎 Skill](https://chatgpt.com/plugins/plugins_6ae71c4da6508191ad13b744c6897aff) 会话。

Skill 用 `scripts/zhiyan_packet.py unpack <任务.zip> <新目录>` 校验并解包。按 manifest 的适配器读主库，使用现行原生入口完成 A，确认后执行 B。生成待确认 A 回包时，用 `pack <任务.zip> <A运行目录> A <回包.zip> <原生A输出.md>`。生成 B 回包时，用 `pack <任务.zip> <B运行目录> B <回包.zip> <原生导出的.xlsx>`，旁边须有对应的原生导出凭证。

回包从网页「Skill 交接」导入。网页保留 A/B 和版本标记，重复导入同一结果对应同一条记录。A 选择和证据封存仍由 Skill 原有确认流程处理。

旧版首屏回包可继续导入。随源包保留的 `skill.py` 只用于复查旧 3.0.2 交接。新版交接使用 `packet.py`，与插件自带的 `zhiyan_packet.py` 同源。
