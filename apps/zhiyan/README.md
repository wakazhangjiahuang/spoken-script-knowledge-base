# 口播稿引擎｜知演工作台

本目录是网页的维护源。策略索引与模板来自上传的知演 V2.1 源码，业务资料统一从本私有仓库的四赛道与现行登记取得。

- [打开知演独立工作台](https://spoken-script-workbench.wakazhang.chatgpt.site/)
- [口播稿引擎 Skill](https://chatgpt.com/plugins/plugins_6ae71c4da6508191ad13b744c6897aff)
- [四赛道入口](../../README.md)
- [任务包交接](bridge/README.md)
- [知演 V2.1 上游说明](upstream-readme.md)

运行 `python3 apps/zhiyan/checks/build.py`，然后在浏览器打开 `apps/zhiyan/_site/index.html`，或用静态站点服务该目录。公开构建输入仅为本目录的网页、公开策略与模板、已有运行库。客户原件及回包保存在当前浏览器，可使用新版备份迁移。私有赛道资料通过授权的仓库/Skill 读取。

原知演仓库及其 Pages 是备份。旧网页上的本机记录请在旧网页导出，再到新网页恢复。V2.1 备份覆盖账号、创作记录和关联原件。新版备份还覆盖回包、挂载知识与模板变量。
