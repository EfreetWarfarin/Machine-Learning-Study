# Machine Learning Study

这是一个以原理、代码和工程实践为主线的机器学习学习仓库。课程从必要数学工具开始，逐步进入经典机器学习、深度学习，并通过四个小规模工程任务完成训练、推理和测试闭环。

当前状态：仓库脚手架已建立，课程尚未开始。实际进度以 [study_log.md](study_log.md) 为准。

## 学习方式

1. 阅读 `Syllabus.md`，按内容顺序学习，不按日历追赶进度。
2. 每份讲义包含目标、原理、示例、实践和验收检查。
3. 遇到问题时先尝试，由 AI 一次给出一个提示，并记录关键错误。
4. Notebook 完整运行、实践通过且学习者明确回复“完成”后，才开始本讲复盘。
5. 完成模块后更新日志、签名提交并推送远端。

教学要求和 AI 行为规则见 [AGENTS.md](AGENTS.md)。

## 课程路径

- `01_mathematical_foundations`：NumPy、线性代数工具、概率与估计、梯度与优化。
- `02_machine_learning`：工作流、回归、分类、模型选择、树模型、无监督学习和评估。
- `03_deep_learning`：MLP、反向传播、PyTorch 和 CNN。
- `04_engineering_practice`：表格分类、数字识别、图像分割和目标追踪。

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
04_engineering_practice/       # 四个工程实践项目
Syllabus.md                    # 内容大纲与验收标准
study_log.md                   # 实际进度与复盘
requirements.txt               # Python 依赖
```

## 版本控制

原始数据、模型产物、虚拟环境和缓存不会进入 Git。每完成一个模块，AI 使用签名提交并推送到 `origin/main`。
