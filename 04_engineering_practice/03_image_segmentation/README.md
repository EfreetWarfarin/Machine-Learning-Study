# 图像分割：合成几何图形

## 目标

在可控的小型语义分割任务上理解像素级分类、分割损失和 IoU 评估，并使用小型 U-Net 完成训练、推理和测试。

## 计划方法

- 使用固定随机种子生成 64×64 RGB 图像及像素掩码。
- 类别包括背景、圆形和矩形；训练集 512 个样本，测试集 128 个样本。
- 尝试小型 U-Net 与交叉熵损失，可选比较 Dice 损失。
- 保存预测掩码和叠加可视化，报告像素准确率和 IoU。

## 待实现命令

```powershell
python train.py --data-dir data --artifact-dir artifacts --seed 42 --max-samples 512
python evaluate.py --data-dir data --artifact-dir artifacts
python predict.py --artifact-dir artifacts --input <image-path> --output <mask-path>
python -m unittest discover -s tests -v
```

脚本将在项目学习阶段实现，不预写答案代码。

## 验收

- 数据生成在固定种子下完全可复现。
- CPU 小批量训练可完成。
- 测试集 IoU 不低于 0.5。
- 推理输出与输入图像尺寸一致的掩码。
