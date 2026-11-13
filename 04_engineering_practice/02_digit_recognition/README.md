# 数字识别：MNIST

## 目标

使用 PyTorch 小型 CNN 完成 MNIST 手写数字识别，掌握图像分类的训练、验证、推理和 checkpoint 流程。

## 计划方法

- 通过 torchvision 下载 MNIST，并确定性地抽取小规模训练和测试子集。
- 使用 1–3 个 epoch 的小批量 CPU 训练建立可复现基线。
- 报告 Accuracy、混淆矩阵和典型错误样本。
- 保存模型参数与运行配置，支持从 checkpoint 推理。

## 待实现命令

```powershell
python train.py --data-dir data --artifact-dir artifacts --seed 42 --max-samples 10000
python evaluate.py --data-dir data --artifact-dir artifacts
python predict.py --artifact-dir artifacts --input <image-path> --output predictions.csv
python -m unittest discover -s tests -v
```

脚本将在项目学习阶段实现，不预写答案代码。

## 验收

- CPU 小批量训练可完成。
- 在小规模测试集上准确率不低于 90%。
- checkpoint 可重新加载并完成单张或批量推理。
- 单元测试不依赖 MNIST 下载。
