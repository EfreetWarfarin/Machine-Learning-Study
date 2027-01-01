# 深度学习基础

本阶段先用手写计算理解神经网络，再过渡到 PyTorch 工程实现，并在 CPU 上训练小型 CNN。

## 必修

| 讲义 | 前置 | 学时 | 原理与实践 |
|---|---|---:|---|
| [DL03-01 MLP 与反向传播](01_mlp_from_scratch.ipynb) | ML02-03、M01-03 | 10 | 前向、激活、交叉熵和 NumPy 反向传播，分层核对梯度 |
| [DL03-02 PyTorch 训练循环](02_pytorch_training_loop.ipynb) | DL03-01 | 10 | Tensor、autograd、Dataset、DataLoader、验证与 checkpoint，比较重载和续训 |
| [DL03-03 CNN 与泛化](03_cnn_and_generalization.ipynb) | DL03-02 | 10 | 卷积、池化、感受野、增强、Dropout 与早停，检查标签语义 |

## 进阶选修

| 讲义 | 前置 | 学时 | 原理与实践 |
|---|---|---:|---|
| [DL03-04 神经网络训练与调试](04_training_debugging.ipynb) | DL03-02 | 8 | 初始化、梯度检查、Adam、学习率和数值稳定性，定位首个异常 |
| [DL03-05 视觉网络结构](05_vision_architectures.ipynb) | DL03-03 | 8 | BatchNorm、残差、编码器与解码器、跳跃连接，核对奇数尺寸 |
| [DL03-06 迁移学习与微调](06_transfer_learning.ipynb) | DL03-05 | 8 | 本地预训练、特征提取、冻结和微调，比较参数量与验证表现 |

## 阶段验收与衔接

第三讲末独立复现训练故障。之后进入[数字识别](../04_engineering_practice/02_digit_recognition/README.md)。视觉结构与迁移学习可以选修，必修分割项目另含跳跃连接入门。

使用 Python 3.11 内核。先回答前置问题，按顺序运行示例，完成实践与迁移题后重启内核并全部运行。保留判断、关键输出和结论，按[课程规则](../AGENTS.md)复盘。
