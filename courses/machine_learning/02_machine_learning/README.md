# 机器学习基础

本阶段建立从问题定义、数据划分、基线、训练、验证到误差分析的完整机器学习工作流。

## 必修

| 讲义 | 前置 | 学时 | 原理与实践 |
|---|---|---:|---|
| [ML02-01 工作流与泛化](01_ml_workflow.ipynb) | M01-03 | 8 | 监督与无监督、三份划分、基线与泄漏，用重复抽样解释偏差和方差 |
| [ML02-02 线性回归](02_linear_regression.ipynb) | ML02-01 | 8 | MSE、正规方程与梯度下降，读残差图诊断欠拟合与外推 |
| [ML02-03 逻辑回归](03_logistic_regression.ipynb) | ML02-02 | 8 | Sigmoid、交叉熵与决策边界，按误判成本定阈值 |
| [ML02-04 正则化与模型选择](04_model_selection_and_regularization.ipynb) | ML02-03 | 8 | L1/L2、折内预处理、交叉验证与超参数选择，用学习曲线判断数据需求 |
| [ML02-05 树模型与集成](05_tree_models_and_ensembles.ipynb) | ML02-04 | 8 | 决策树、随机森林和梯度提升，核对切点收益与类别编码 |
| [ML02-06 无监督学习](06_unsupervised_learning.ipynb) | ML02-01 | 8 | K-means、PCA 与轮廓系数，比较压缩误差和聚类稳定性 |
| [ML02-07 指标与误差分析](07_metrics_and_error_analysis.ipynb) | ML02-04 | 8 | 混淆矩阵、Precision/Recall/F1、ROC-AUC 与 PR，在类别不平衡下做切片分析 |

## 进阶选修

| 讲义 | 前置 | 学时 | 原理与实践 |
|---|---|---:|---|
| [ML02-08 数据探索与特征工程](08_feature_engineering.ipynb) | ML02-02 | 8 | 缺失、离群、编码、特征构造与 Pipeline，比较两套预处理并检查泄漏 |
| [ML02-09 距离、核方法与异常检测](09_distance_and_anomalies.ipynb) | ML02-06、ML02-07 | 8 | KNN、核 SVM、Isolation Forest 和 LOF，审查缩放后的邻居及异常排序 |
| [ML02-10 时间序列与模型解释](10_time_series.ipynb) | ML02-05 | 8 | 滞后特征、滚动验证、排列重要性和消融，审查预测时的信息边界 |

## 阶段验收与衔接

第七讲末独立设计防泄漏验证。结合第五讲进入[表格分类](../04_engineering_practice/01_tabular_classification/README.md)。选修第八讲对接房价回归，第九讲对接异常检测，第十讲对接需求预测。

使用 Python 3.11 内核。先回答前置问题，按顺序运行示例，完成实践与迁移题后重启内核并全部运行。保留判断、关键输出和结论，按[课程规则](../AGENTS.md)复盘。
