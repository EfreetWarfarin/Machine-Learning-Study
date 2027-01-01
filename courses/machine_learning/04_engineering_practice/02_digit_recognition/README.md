# 数字识别：MNIST

E04-02 必修 · 14 学时 · 前置 DL03-03

## 目标

使用 PyTorch 小型 CNN 完成 MNIST 手写数字识别，掌握图像分类的训练、验证、推理和 checkpoint 流程。

## 计划方法

- 通过 torchvision 下载 MNIST，并确定性地抽取小规模训练和测试子集。
- 使用 1–3 个 epoch 的小批量 CPU 训练建立可复现基线。
- 报告 Accuracy、混淆矩阵和典型错误样本。
- 保存模型参数与运行配置，支持从 checkpoint 推理。

## 数据与运行约定

torchvision MNIST，见[数据说明](data/README.md)。启动前核对原始发布者的许可和引用要求，未核实前不分发。自拍样本仅本地使用。

遵循[统一工程交付与测试要求](../README.md)。准备数据时在 `data/processed/example.png` 放置示例图像。原始数据、衍生样本和产物分别使用 `data/raw/`、`data/processed/`、`artifacts/`。训练参数 `--max-samples` 限制抽样规模。

## 项目讲义

**前置检查**　一张 28×28 灰度图在模型中应有几条轴？单张与批量推理能否共用同一条预处理路径？

### 从像素到十个分数

灰度图进入 CNN 前统一为 (N,1,28,28)。字节像素先转换到浮点范围 [0,1]，若读取函数已完成这一步就不能再除以 255。均值与标准差从训练子集估计。输入背景的明暗方向、字符占比和居中方式都应在训练和推理间一致。

可以从卷积、ReLU、池化的重复组合开始。两次 2 倍池化将 28 缩到 14 再到 7，末端聚合特征后输出十个 logits。交叉熵使用类别索引，预测取类别轴最大值。不要把大小为 1 的批量轴一起压掉。

### 离线小实验

```python
import torch
x = torch.zeros(2, 1, 28, 28, dtype=torch.uint8)
x[:, :, 8:20, 12:15] = 255
a = x.float()/255
b = a/255
for v in [a, b, 1-a]:
    print(tuple(v.shape), v.amin().item(), v.amax().item(), v.mean().item())
assert a[0:1].shape == (1, 1, 28, 28)
```

三组张量的形状都合法，数值范围和前景比例却不同。双重缩放会压低对比度，反色会改变背景。只看尺寸很难发现这些故障。

### 从示例到项目

1. 按下方约定保存官方行索引和类别数量。训练加载器洗牌，验证和测试关闭随机增强，Windows 先用单进程加载。先验证能否拟合一小批。
2. 记录每轮按样本加权的交叉熵和准确率。固定初始权重和批次，仅改变是否有轻微平移增强。保存验证表现最佳的权重。
3. 预测读取灰度 PNG，输出文件标识、数字和最大类别概率。检查同一图在单张和批量中十个分数的最大差。
4. 在轮末保存随机状态、优化器、模型和轮次。比较连续训练与中断续训。用合成笔画覆盖全黑、错误通道、反色与重复缩放。

### 迁移与验收

将应用场景换为手机拍摄的数字。先列出与训练图的三处差异，只改一种预处理并记录变化。提交固定测试集准确率、十类混淆矩阵、易混类别和重载结果。自拍数据的表现另外报告。

按[统一验收流程](../README.md)保存实验与排错证据。项目总结留到实践通过、学习者确认完成后复盘。

## 待实现命令

```powershell
python3.11 train.py --data-dir data --artifact-dir artifacts --seed 42 --max-samples 10000
python3.11 evaluate.py --data-dir data --artifact-dir artifacts
python3.11 predict.py --artifact-dir artifacts --input data/processed/example.png --output artifacts/predictions.csv
python3.11 -m unittest discover -s tests -v
```

脚本将在项目学习阶段实现，不预写答案代码。

## 验收

- CPU 小批量训练可完成。
- 在小规模测试集上准确率不低于 90%。
- checkpoint 可重新加载并完成单张或批量推理。
- 单元测试不依赖 MNIST 下载。

## 评估口径与排查任务

官方训练集抽取 10000 张，其中 1000 张验证。用独立的种子 42 从官方测试集按类别各抽 100 张，保存索引。该 1000 张固定测试集 Accuracy ≥ 90%。

中断并恢复训练，核对 epoch、优化器与模型参数。比较单张与批量结果，用自制手写图片分析反色、居中或缩放导致的偏差。
