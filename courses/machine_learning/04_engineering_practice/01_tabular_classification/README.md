# 表格分类：Adult Income

E04-01 必修 · 14 学时 · 前置 ML02-05、ML02-07

## 目标

使用 Adult Income 数据预测个人年收入是否超过 50K，完成数据划分、预处理、模型比较、评估和模型持久化。

## 计划方法

- 使用 `sklearn.pipeline.Pipeline` 组合类别特征与数值特征预处理。
- 使用多数类基线和逻辑回归建立基线。
- 比较 `HistGradientBoostingClassifier`，使用交叉验证选择主要超参数。
- 报告 Accuracy、Precision、Recall、F1 和 ROC-AUC，并分析类别不平衡。
- 将模型保存为 `artifacts/` 下的 joblib 文件。

## 数据与运行约定

OpenML adult v2，见[数据说明](data/README.md)。下载前核对 OpenML 与 UCI 的版本、引用和许可，未核实前不分发。

遵循[统一工程交付与测试要求](../README.md)。准备数据时在 `data/processed/example.csv` 放置示例CSV。原始数据、衍生样本和产物分别使用 `data/raw/`、`data/processed/`、`artifacts/`。训练参数 `--max-samples` 限制抽样规模。

## 项目讲义

**前置检查**　如果同一批申请只有 20% 属于高收入，始终预测低收入会得到多高的 Accuracy？能否识别任何高收入样本？

![表格变换在哪一步学到参数](flow.svg)

验证集引入一个新职业，核查编码列次序与输出宽度是否改变。



### 一行记录怎样变成模型输入

把超过 50K 定为正类。读取时先核对标签取值、空格和缺失标志，固定列名和类型。年龄、每周工时等连续列可用中位数填补，逻辑回归分支再标准化。职业等类别列可单独标明缺失，独热编码保留各类独立效应。一个类别若训练时从未出现，推理时无法凭空知道它的系数。

逻辑回归把各列对数几率贡献相加，适合做可解释的起点。直方图梯度提升用逐轮修正的树表达交互，例如工时对不同职业的影响不同。对低基数表可先共用稠密编码比较模型，注意独热列太多时内存会膨胀。特征选择还要考虑是否可在预测时取得、是否含敏感信息或代理变量。只做教学分析，不据此对个人做实际决策。

### 离线小实验

```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

train = pd.DataFrame({"job": ["A", "B", "A"]})
query = pd.DataFrame({"job": ["B", "C"]})
encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False).fit(train)
out = encoder.transform(query)
print(encoder.get_feature_names_out(), out)
assert out.shape == (2, 2) and out[1].sum() == 0
```

第二条查询全部为零，表示没有任何已学类别命中。若同时丢弃某一参考列，参考类与未知类就可能无法区分。统计未知率有助于发现线上字段变化。

### 从示例到项目

1. 在模型外先划分行，核对重复记录。对训练部分用分层交叉验证，所有填补和编码都在折内学。用训练多数类作零成本参照。
2. 固定预处理、划分与评价口径，只改变分类器。再固定分类器单独比较一个超参数。最后在验证集锁定阈值。
3. 将完整 Pipeline 与正类定义保存。输入 CSV 每行含稳定标识与原始字段，输出保留标识、正类概率和预测类别。按模型的 classes_ 定位正类列。
4. 用微型表覆盖列顺序改变、整列缺失、空白值及新职业。把一个验证字段改成极端值，记录训练统计量及重载概率差。

### 迁移与验收

换一批职业构成明显不同的样本，预测整体准确率和分职业召回率可能怎样变化。提交多数类及两模型的同口径结果、分组正例数、未见类别计数与重载检查。没有正例的组单独注明。

按[统一验收流程](../README.md)保存实验与排错证据。项目总结留到实践通过、学习者确认完成后复盘。

## 待实现命令

```powershell
python3.11 train.py --data-dir data --artifact-dir artifacts --seed 42 --max-samples 8000
python3.11 evaluate.py --data-dir data --artifact-dir artifacts
python3.11 predict.py --artifact-dir artifacts --input data/processed/example.csv --output artifacts/predictions.csv
python3.11 -m unittest discover -s tests -v
```

脚本将在项目学习阶段实现，不预写答案代码。

## 验收

- 测试集表现优于多数类基线。
- 模型可重新加载并完成批量推理。
- 固定种子下配置和指标结构可复现。
- 单元测试在无网络条件下通过。

## 评估口径与排查任务

按收入标签分层划分训练、验证、测试集（70/15/15）。在同一测试集上，Accuracy 必须超过始终预测训练集多数类的基线。仅在验证集调整阈值，报告不同职业分组的召回率。

注入缺失值和未见类别，检查预处理能否重载。更改测试特征后重新验证训练统计量不受影响。
