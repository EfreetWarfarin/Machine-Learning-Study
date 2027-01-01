# AI 应用开发学习项目

用一套多路视频分析系统检验独立开发能力。从两份会相互影响的帧记录开始，逐步做到替换来源、评估模型、控制过载、复现故障，最终能在新进程启动一个小型视觉服务并解释它的限制。

[学习进度与模块直达](learning_index.md) · [求职路线与先修](Syllabus.md) · [视频任务书](projects/video_analytics/README.md) · [独立复测](assessments/README.md)

## 从哪里继续

| 学习线 | 当前入口 | 第一个动作 |
|---|---|---|
| 数学与模型 | [M01-04 矩阵与统计直觉](courses/machine_learning/01_mathematical_foundations/04_matrix_and_statistics.ipynb) | 从讲义附录的秩亏问题恢复，先分别判断解的存在性、参数唯一性、训练集预测唯一性。之后进入 [ML02-01 工作流与泛化](courses/machine_learning/02_machine_learning/01_ml_workflow.ipynb) |
| 独立编程 | [P01 对象与引用](courses/python_engineering/p01_objects/README.md) | 先不运行诊断代码，画出浅拷贝前后名字、外层列表和内层列表的关系，预测两次比较及修改结果 |
| 共用项目 | [双源管理任务](projects/video_analytics/README.md) | P01 先检验两路记录是否独立，P02 再管理资源。实现前写下一条会暴露错误的输入和预期 |

学习状态以[从课程日志生成的索引](learning_index.md)为准。每门课至多一个模块进行中，全项目最多两条学习线。项目与课程共用一份实现和测试。新模块在明确开始时登记，课程按掌握程度推进。

## 有哪些材料

| 课程 | 可以直接使用 | 后续展开 |
|---|---|---|
| [机器学习](courses/machine_learning/README.md) | 四个阶段、20 份 Notebook、12 份工程任务书和离线示例 | 训练脚本、测试与报告由学习者在项目阶段交付 |
| [Python 与软件工程](courses/python_engineering/README.md) | P01、P02 讲义、示例和示例测试 | P03～P06 模块卡 |
| [深度学习进阶](courses/deep_learning_extensions/README.md) | V01～V04 的先修、对照实验和验收条件 | 按学习反馈补全讲义 |
| [模型部署](courses/deployment/README.md) | D01～D03 的交付与故障实验设计 | 启动时隔离并验证部署依赖 |

## 第一次运行

在仓库根目录用 Python 3.11 执行。下面三条命令仅需标准库，不会访问相机、网络或下载模型。

```powershell
python3.11 -B -m unittest discover -s courses/python_engineering/tests -t courses/python_engineering -v
python3.11 -B projects/video_analytics/check_contract.py --samples
python3.11 -B -m unittest discover -s projects/video_analytics/tests -t projects/video_analytics -v
```

以上测试验证教学示例、合成输入和检查工具。提交自己的适配器后再运行 `python3.11 projects/video_analytics/check_contract.py`。缺少实现时应返回 2。通过公开检查后，仍需独立测试打开和关闭故障、解释设计，并换场景复测。

学习机器学习课程时，在选定的 Python 3.11 环境中执行下列命令，VS Code 打开 Notebook 选择同一内核。CPU 小样本、随机种子 42。外部数据只在对应项目启动后按许可获取。

```powershell
python3.11 -m pip install -r courses/machine_learning/requirements.txt
python3.11 tools/learning_index.py --check
```

## 一次练习如何留下证据

先说明输入输出，再独立写反例和测试。从空白文件实现，保留第一次失败的证据。修复后重放同一输入，然后换一项约束复测。查阅资料、AI 提示和本人独立工作的范围分别说明。个人记录使用[本地模板](assessments/evidence_template.md)。

[教学与提交规则](AGENTS.md) · [原课程大纲](courses/machine_learning/Syllabus.md)
