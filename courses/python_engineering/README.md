# Python 与软件工程

[总入口](../../README.md) · [本课学习日志](study_log.md) · [贯穿项目](../../projects/video_analytics/README.md)

从能看懂一段代码走到能独立说明对象归属、定义接口、复现错误，再独立交付一个可测试的模块。与机器学习课并行，不要求先学完数学。首次进入请打开 [P01 的诊断题](p01_objects/README.md)，在运行前画出两层列表之间的引用。

| 编号 | 主题 | 前置 | 当前材料 |
|---|---|---|---|
| P01 | [对象、作用域与容器](p01_objects/README.md) | 函数、循环和基础语法 | 讲义、独立示例、练习与验收（4 学时） |
| P02 | [函数接口与资源管理](p02_interfaces/README.md) | P01 | 讲义、独立示例、双源任务与验收（6 学时） |
| <a id="p03"></a>P03 | [迭代与资源生命周期](p03_iteration/README.md) | P02 | 6 学时 |
| <a id="p04"></a>P04 | [软件包与事件测试](p04_packages/README.md) | P03 | 6 学时 |
| <a id="p05"></a>P05 | [并发、队列与背压](p05_concurrency/README.md) | P04 | 8 学时 |
| <a id="p06"></a>P06 | [异步与故障恢复（进阶）](p06_recovery/README.md) | P05 | 8 学时 |

## 运行示例

从仓库顶层进入本目录。Python 3.11 标准库即可，无需安装其他依赖或访问网络。

```powershell
Set-Location courses/python_engineering
python3.11 -B p01_objects/ledger_demo.py
python3.11 -B p02_interfaces/quote_demo.py
python3.11 -B -m unittest discover -s tests -v
```

测试只检查示例和故意构造的反例，未覆盖学习者尚未编写的作业。资料中分开的诊断片段可能故意触发异常，请单独运行并解释。

## 独立实践与复测

先写预期、输入约束和一个能击穿错误实现的反例，再从空白 `.py` 文件写实现及自己的测试。每个算法都要解释循环不变量、时间和空间复杂度，并在不同规模下记录测量办法。至少有一次离开原接口，用未见数据复测。可查标准库文档。保留最初失败、提示、修改依据与回归结果，区分独立通过和提示后通过。用[复测说明](../../assessments/README.md)安排复测，只有实际发生后才记录日期。

P01 的记录实验和 P02 的管理器都放到视频项目中，后续沿用同一份实现。项目测试通过后，还需要能够解释反例和迁移结论。首轮从本地合成输入开始，不提前安装视频或部署组件。
