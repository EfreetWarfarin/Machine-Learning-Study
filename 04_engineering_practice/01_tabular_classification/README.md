# 表格分类：Adult Income

## 目标

使用 Adult Income 数据预测个人年收入是否超过 50K，完成数据划分、预处理、模型比较、评估和模型持久化。

## 计划方法

- 使用 `sklearn.pipeline.Pipeline` 组合类别特征与数值特征预处理。
- 使用多数类基线和逻辑回归建立基线。
- 比较 `HistGradientBoostingClassifier`，使用交叉验证选择主要超参数。
- 报告 Accuracy、Precision、Recall、F1 和 ROC-AUC，并分析类别不平衡。
- 将模型保存为 `artifacts/` 下的 joblib 文件。

## 待实现命令

```powershell
python train.py --data-dir data --artifact-dir artifacts --seed 42 --max-samples 8000
python evaluate.py --data-dir data --artifact-dir artifacts
python predict.py --artifact-dir artifacts --input <csv-path> --output predictions.csv
python -m unittest discover -s tests -v
```

脚本将在项目学习阶段实现，不预写答案代码。

## 验收

- 测试集表现优于多数类基线。
- 模型可重新加载并完成批量推理。
- 固定种子下配置和指标结构可复现。
- 单元测试在无网络条件下通过。
