# 机器学习学习大纲

## 1. 学习目标

完成本课程后，学习者应能够：

- 用线性代数、概率和梯度视角解释常见机器学习算法。
- 使用 NumPy 实现核心计算，使用 scikit-learn 建立可靠的经典机器学习流程。
- 使用 PyTorch 编写、训练、评估和保存小型神经网络。
- 识别数据泄漏、错误评估、不可复现和过拟合等常见工程问题。
- 独立完成表格分类、数字识别、图像分割和目标追踪的小批量训练、推理与测试。

## 2. 前置知识与工作量

已知条件：掌握 Python 和微积分；概率论、线性代数与 NumPy 需要按机器学习需要补强。

推荐投入：每周 10–12 小时。总预计 168 学时，按实际理解情况完成，不设日历截止日期。

学习顺序由前置内容决定：数学基础 → 机器学习基础 → 深度学习基础 → 工程实践。工程实践也会复用前面模块，不要求所有理论完全结束后才开始第一个项目。

## 3. 阶段与模块

### 3.1 数学基础

| 编号 | 模块 | 核心内容 | 讲义 | 前置 | 学时 |
|---|---|---|---|---|---:|
| M01-01 | NumPy 与线性代数工具 | 数组、广播、向量/矩阵运算、范数、点积、矩阵乘法 | `01_numpy_and_linear_algebra.ipynb` | Python | 8 |
| M01-02 | 概率与估计 | 随机变量、分布、期望、方差、条件概率、贝叶斯、似然与 MLE | `02_probability_and_estimation.ipynb` | M01-01 | 8 |
| M01-03 | 梯度与优化 | 偏导、链式法则、梯度、损失曲面、梯度下降与随机梯度下降 | `03_gradients_and_optimization.ipynb` | M01-02 | 8 |

### 3.2 机器学习基础

| 编号 | 模块 | 核心内容 | 讲义 | 前置 | 学时 |
|---|---|---|---|---|---:|
| ML02-01 | 工作流与泛化 | 监督/无监督、训练/验证/测试、基线、数据泄漏、偏差与方差 | `01_ml_workflow.ipynb` | M01 | 8 |
| ML02-02 | 线性回归 | MSE、正规方程、梯度下降、残差和线性模型边界 | `02_linear_regression.ipynb` | ML02-01 | 8 |
| ML02-03 | 逻辑回归 | Sigmoid、交叉熵、决策边界、概率输出 | `03_logistic_regression.ipynb` | ML02-02 | 8 |
| ML02-04 | 正则化与模型选择 | L1/L2、交叉验证、学习曲线、超参数选择 | `04_model_selection_and_regularization.ipynb` | ML02-03 | 8 |
| ML02-05 | 树模型与集成 | 决策树、随机森林、梯度提升、特征预处理 | `05_tree_models_and_ensembles.ipynb` | ML02-04 | 8 |
| ML02-06 | 无监督学习 | K-means、PCA、降维与聚类评估 | `06_unsupervised_learning.ipynb` | ML02-01 | 8 |
| ML02-07 | 指标与误差分析 | 混淆矩阵、Precision/Recall/F1、ROC-AUC、类别不平衡和切片分析 | `07_metrics_and_error_analysis.ipynb` | ML02-04 | 8 |

### 3.3 深度学习基础

| 编号 | 模块 | 核心内容 | 讲义 | 前置 | 学时 |
|---|---|---|---|---|---:|
| DL03-01 | MLP 与反向传播 | 前向计算、激活函数、交叉熵、链式法则、NumPy 反向传播 | `01_mlp_from_scratch.ipynb` | ML02-03、M01-03 | 10 |
| DL03-02 | PyTorch 训练循环 | Tensor、autograd、Dataset/DataLoader、训练/验证、checkpoint | `02_pytorch_training_loop.ipynb` | DL03-01 | 10 |
| DL03-03 | CNN 与泛化 | 卷积、池化、感受野、数据增强、Dropout、早停 | `03_cnn_and_generalization.ipynb` | DL03-02 | 10 |

### 3.4 工程实践

| 编号 | 项目 | 数据与模型 | 训练与验收 | 学时 |
|---|---|---|---|---:|
| E04-01 | 表格分类 | Adult Income；sklearn Pipeline、逻辑回归、HistGradientBoosting | 优于多数类基线；保存模型；CLI 推理和测试 | 14 |
| E04-02 | 数字识别 | MNIST 子集；PyTorch 小型 CNN | 小批量训练；测试准确率 ≥ 90%；保存 checkpoint | 14 |
| E04-03 | 图像分割 | 固定种子生成的几何图形；小型 U-Net | 输出像素掩码；测试集 IoU ≥ 0.5 | 16 |
| E04-04 | 目标追踪 | 固定种子生成的运动视频；patch 分类器、OpenCV 局部搜索 | 输出轨迹；成功率 ≥ 0.8；测试 IoU 计算 | 14 |

## 4. 每个模块的交付物

讲义模块的交付物包括：

- 可从上到下运行的 Notebook。
- 学习者完成的实践代码和简短的原理说明。
- 通过本讲验收检查。
- 学习日志中的实际日期、问题与复盘。

工程项目的统一目录为：

```text
data/
src/
tests/
artifacts/
train.py
predict.py
evaluate.py
README.md
```

每个项目必须完成小批量训练、模型加载、推理、评估和自动化测试。训练产物写入 `artifacts/`，不提交到 Git。

## 5. 完成标准

- Notebook 在干净内核中无错误运行。
- 实践验收检查通过。
- 学习者能解释核心原理，并明确发送“完成”。
- 工程项目的单元测试、训练、推理和评估命令均通过。
- 签名提交和 `git push origin main` 成功。

## 6. 不在本课程范围

- Transformer、LLM 和大模型训练。
- 多 GPU、分布式训练和大型数据集。
- 云平台部署、在线服务和完整 MLOps 平台。
- 过深的数学证明；数学只覆盖理解和实现算法所需内容。
