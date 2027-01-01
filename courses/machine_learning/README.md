# Machine Learning Study

[返回总入口](../../README.md) · [跨课程路线](../../Syllabus.md) · [学习索引](../../learning_index.md)

本课程可独立学习。以下环境命令从 `courses/machine_learning/` 运行，工程命令从各项目目录运行。

这是一个以原理、代码和工程实践为主线的机器学习学习仓库。课程从必要数学工具开始，逐步进入经典机器学习、深度学习，并通过四个小规模工程任务完成训练、推理和测试闭环。

当前模块和实际进度统一记录在 [学习日志](study_log.md)。必修 168 学时，进阶选修 142 学时，全部完成预计 310 学时。

## 学习方式

1. 阅读 `Syllabus.md`，按内容顺序学习，不按日历追赶进度。
2. 每份讲义包含目标、原理、示例、实践和验收检查。
3. 遇到问题时先尝试，由 AI 一次给出一个提示，并记录关键错误。
4. 讲义通过干净内核运行，工程项目通过训练、重载、推理、评估和离线测试。学习者通过实践、解释原理并明确回复“完成”后再复盘。
5. 签名提交模块并核对远端后，更新完成状态，再单独签名提交并同步日志。

教学要求和 AI 行为规则见 [AGENTS.md](AGENTS.md)。

## 课程路径

- [01_mathematical_foundations](01_mathematical_foundations/README.md)：NumPy、线性代数工具、概率与估计、梯度与优化。
- [02_machine_learning](02_machine_learning/README.md)：工作流、回归、分类、模型选择、树模型、无监督学习和评估。
- [03_deep_learning](03_deep_learning/README.md)：MLP、反向传播、PyTorch 和 CNN。
- [04_engineering_practice](04_engineering_practice/README.md)：表格分类、数字识别、图像分割和目标追踪。

前三阶段共 20 份 Notebook，其中 7 份进阶选修。工程实践的各项目 README 提供分步讲义和离线示例，正式脚本由学习者在项目阶段实现。

工程进阶可选房价回归、异常检测、需求预测、综合交付、文本分类、推荐系统、真实图像分类与目标检测。参见[工程实践指南](04_engineering_practice/README.md)。

详细模块、前置关系和预计学时见 [Syllabus.md](Syllabus.md)。

## 环境

要求使用 Python 3.11，并安装 VS Code 的 Python 与 Jupyter 扩展。讲义直接通过 VS Code Notebook 运行，不需要额外安装 JupyterLab。

首次运行 `.ipynb` 时，在 VS Code 右上角选择 Python 3.11 内核。命令行依赖检查可在 PowerShell 7 中执行：

```powershell
python3.11 -m pip install -r requirements.txt
python3.11 -c "import numpy, pandas, matplotlib, sklearn, torch, torchvision, cv2, ipykernel"
```

本机无 GPU。课程和项目默认以小批量在 CPU 上运行，随机种子为 `42`。

## 目录

```text
01_mathematical_foundations/   # 数学工具讲义
02_machine_learning/           # 经典机器学习讲义
03_deep_learning/              # 深度学习讲义
04_engineering_practice/       # 四个必修项目与八个进阶项目
Syllabus.md                    # 内容大纲与验收标准
study_log.md                   # 实际进度与复盘
requirements.txt               # Python 依赖
```

## 版本控制

原始数据、模型产物、虚拟环境和缓存不会进入 Git。每完成一个模块，AI 使用签名提交并推送到 `origin/main`。
