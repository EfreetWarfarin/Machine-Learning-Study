# 目标追踪：合成运动视频

## 目标

通过合成视频理解单目标追踪中的目标表示、候选位置搜索、相似度评分和轨迹评估。

## 计划方法

- 生成 100 帧合成视频，包含运动目标、背景和干扰物。
- 在目标周围采样正样本，在远离目标的位置采样负样本，训练 patch 分类器。
- 对每帧局部候选块评分，选择最高分位置并输出轨迹。
- 报告中心点误差、IoU 和成功率。

## 待实现命令

```powershell
python train.py --data-dir data --artifact-dir artifacts --seed 42 --max-samples 100
python evaluate.py --data-dir data --artifact-dir artifacts
python predict.py --artifact-dir artifacts --input <video-dir-path> --output track.csv
python -m unittest discover -s tests -v
```

脚本将在项目学习阶段实现，不预写答案代码。

## 验收

- 合成视频在固定种子下可复现。
- 每帧输出目标中心坐标和边界框。
- 成功率不低于 0.8。
- 单元测试覆盖 IoU 计算和轨迹输出格式。
