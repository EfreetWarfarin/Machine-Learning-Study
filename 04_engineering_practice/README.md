# 工程实践

本阶段通过四个经典任务建立训练、推理、评估和测试闭环。项目使用小批量训练，确保在当前无 GPU 环境中可完成。

## 项目顺序

1. `01_tabular_classification`：Adult Income 表格分类。
2. `02_digit_recognition`：MNIST 数字识别。
3. `03_image_segmentation`：合成几何图形语义分割。
4. `04_object_tracking`：合成运动视频目标追踪。

## 统一工程约定

- 每个项目包含 `data/`、`src/`、`tests/`、`artifacts/`。
- 完成后提供 `train.py`、`predict.py` 和 `evaluate.py`。
- 公共参数包括 `--data-dir`、`--artifact-dir`、`--seed 42` 和 `--max-samples`。
- 训练产物写入 `artifacts/`，数据和模型均不提交到 Git。
- 单元测试使用 `python3.11 -m unittest discover -s tests -v`，默认不需要联网。
- 测试数据由固定随机种子生成，或使用项目中缓存的小型样本。
