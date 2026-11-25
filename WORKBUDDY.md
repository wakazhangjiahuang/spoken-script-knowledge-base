# WorkBuddy v2.1.0 知识重连

上传包的界面版本为 2.1.0。其实际内置知识快照是 2.0.0，与原仓库固定提交 `917e31c8dae9caf70979ecca479c5d626014763a` 的快照逐文件相同。旧 `assets/connection-config.json` 要求从公开的引擎仓库读 Private 快照，因此会触发可见性检查。

旧版脚本读取 v2 资产形状。需要继续既有任务时，用 `archive/github-v2.0.0.zip` 的原样内容作历史回放，校验从原 manifest 继续执行。新的口播选题或成稿通过 GitHub MCP 精确读取本仓库登记、manifest 与分片，或使用引擎仓库的 `knowledge-mcp/`。保留该轮 registry 与 asset SHA，以及条目 ID、原件定位。既有执行器和历史合同按自己的版本运行。

在 WorkBuddy 配置工具或任务入口时，使用本仓库根目录的 `KNOWLEDGE-REGISTRY.json` 发现当前版本。需要旧版 GitHub 兼容读取时，使用根目录的 `COMPAT-WORKBUDDY.json`。其 `spoken` 项固定到私有仓库里的旧版原样快照，分镜仓库保持原来配置。新版检索索引和旧脚本消费的资产格式各自有入口。
