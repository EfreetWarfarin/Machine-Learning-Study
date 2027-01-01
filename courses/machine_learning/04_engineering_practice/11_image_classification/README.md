# E04-11 真实图像分类

进阶选修，预计 10 学时。前置模块为 DL03-06、E04-02。

## 任务与数据

小型公开图像子集，冻结轻量 CNN 主干。启动时先核对发布方、版本、许可与引用要求，记录在本页后再下载。默认不再分发。

使用 CIFAR-10 两类小样本，每类最多 500 张训练图。使用轻量预训练网络，按原始训练与测试边界抽样。

## 实验与验收

- 固定输入变换与样本，比较只训练分类头和解冻最后一个卷积块。检查冻结层的统计量。
- 比较冻结和局部微调的宏 F1 与 CPU 耗时。
- 按[工程指南](../README.md)提交对照实验、故障复现与修复证据，验证离线测试和模型重载一致性。

## 项目讲义

**前置检查**　把小图放大到预训练网络接受的尺寸，是否会恢复原图没有记录的细节？输入形状正确还能因哪些原因失效？

![冻结后谁还在变](flow.svg)

冻结权重并不会自动冻结所有缓冲区。保持输入固定，检查前向是否改变状态。



### 预训练权重也规定了输入语义

项目使用 CIFAR-10 两个类别。先确定类别和官方类别编号到目标编号 0、1 的映射。像素范围、RGB 顺序、缩放方式、裁剪和通道归一化要与选定权重的约定一致。插值只重新采样已有信息。核验图像数据与预训练权重各自的来源、版本、许可和引用，记录后再下载。可从轻量卷积主干开始，先估计单批 CPU 时间。

冻结主干时把梯度开关和运行模式分开管理。每次调用整个模型的 train 后重新检查冻结层。只训练头时可预先缓存确定性变换后的特征；随机增强、输入变化或解冻后，先前缓存不再代表当前计算。

### 离线小实验

```python
import torch
from torch import nn
torch.manual_seed(42)
layer = nn.BatchNorm2d(3).requires_grad_(False)
x = torch.randn(4, 3, 8, 8) + 2
for training in (True, False):
    layer.train(training)
    before = layer.running_mean.clone()
    with torch.no_grad():
        layer(x)
    print(training, layer.running_mean - before)
```

没有记录梯度时，训练模式仍可改动运行均值。检查冻结是否生效时，要把参数和这些缓冲区都纳入比较。若要研究更新统计量的价值，另做独立实验。

### 从示例到项目

1. 在官方训练侧按类等量抽样并留验证集。单独保存测试侧索引，排查重复图。记录源权重标识、目标类别映射和图像变换。
2. 从同一份主干与新头初值分出两份模型。固定数据、顺序、增强、轮次、头部学习率及 BatchNorm 策略，只改变最后卷积块是否允许更新。核对优化器实际持有的参数。
3. 报告可训练参数量、训练耗时、批量与单张推理耗时、两类 F1 及宏平均。主对照使用相同特征计算方式。若使用缓存，单列预计算成本。
4. 用随机初始化的小网络和合成图做离线测试，覆盖类别顺序颠倒、RGB 通道交换、重复归一化和重载。正式预测输出文件标识与原始类别名。

### 迁移与验收

减半目标训练样本量，提出一项解释微调退化的假设。用训练与验证差距、冻结状态和错分切片验证。说明多花的 CPU 时间是否换来稳定改善。

按[统一验收流程](../README.md)保存实验与排错证据。项目总结留到实践通过、学习者确认完成后复盘。

## 启动项目时实现

创建 `src/`、`tests/`、`configs/`、`reports/`。原始数据放在 `data/raw/`，处理结果和示例输入放在 `data/processed/`，模型和预测放在 `artifacts/`。以下为待实现接口，请在项目实践时实现并验证。

```powershell
python3.11 train.py --config configs/baseline.json --data-dir data --artifact-dir artifacts --seed 42
python3.11 evaluate.py --data-dir data --artifact-dir artifacts
python3.11 predict.py --artifact-dir artifacts --input data/processed/images --output artifacts/labels.csv
python3.11 -m unittest discover -s tests -v
```
