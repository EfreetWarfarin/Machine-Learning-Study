# 数据说明

- 数据来源：MNIST，由 `torchvision.datasets.MNIST` 下载。
- 原始文件存放在 `data/raw/`，处理结果存放在 `data/processed/`。
- 原始数据和处理结果均被 `.gitignore` 排除，不提交到仓库。
- 项目文档应引用 MNIST 原始来源；项目不会重新分发数据文件。
- 单元测试使用固定种子生成的张量，不依赖网络下载。
