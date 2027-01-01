# 工程实践

本阶段通过四个必修和八个选修任务建立训练、推理、评估和测试闭环。项目使用小批量训练，确保在当前无 GPU 环境中可完成。

## 必修项目顺序

1. [01_tabular_classification](01_tabular_classification/README.md)：Adult Income 表格分类。
2. [02_digit_recognition](02_digit_recognition/README.md)：MNIST 数字识别。
3. [03_image_segmentation](03_image_segmentation/README.md)：合成几何图形语义分割。
4. [04_object_tracking](04_object_tracking/README.md)：合成运动视频目标追踪。

## 统一工程约定

- 每个项目包含 `data/`、`src/`、`tests/`、`artifacts/`、`configs/` 和 `reports/`。
- 完成后提供 `train.py`、`predict.py` 和 `evaluate.py`。
- 公共参数包括 `--data-dir`、`--artifact-dir`、`--seed 42` 和 `--max-samples`。
- 训练产物写入 `artifacts/`，数据和模型均不提交到 Git。
- 单元测试使用 `python3.11 -m unittest discover -s tests -v`，默认不需要联网。
- 离线测试数据由固定随机种子生成，不要求本地已有数据缓存。

## 工程交付与测试

各项目 README 包含任务书、分步讲义和可独立运行的 Python 示例。示例用小数组说明一个关键环节，可在 Python 3.11 中直接运行。学习到对应项目时再创建脚本、配置、报告与测试。项目主页中的命令从项目根目录执行，示例输入由项目准备步骤提供。先核实外部数据来源、版本与许可，再缓存到 `data/raw/`。衍生数据写入 `data/processed/`，不提交数据或权重。

1. 训练读取 `configs/baseline.json`，支持 `--config` 指定其他配置，显式命令行参数优先。保存实际参数、数据版本、划分索引、种子、预处理状态、类别映射和模型到 `artifacts/`。评估复用训练时保存的划分，推理只依赖输入和已保存的产物。
2. 先隔离测试集，在训练集或交叉验证训练折拟合预处理器。只用验证集选择模型和阈值。检查划分重叠、重复样本和未来信息。固定种子 42，时间数据按先后划分，视频按完整序列划分。
3. 离线单元测试使用微型合成样本，覆盖指标手算值、输入缺失、错误形状和无效类型。集成测试在临时目录执行 CPU 小规模训练，在新进程中加载模型、预测和评估。比较固定输入的重载前后输出，离散结果一致，浮点结果注明误差容限。测试无需真实数据，正式指标另用约定测试集验收。
4. `reports/experiment_report.md` 记录任务、数据限制、环境版本、复现命令、划分、基线、单变量对照、指标、错误切片和 CPU 耗时。固定输入与批量大小，预热后重复测量并记录中位数。故障记录包含现象、假设、最小复现、修复证据和回归测试。预测文件、运行日志、可视化和模型均写入 `artifacts/`。
5. 学习者独立解释指标选择、失败案例和改进代价。完成条件与日志同步遵循 [AGENTS.md](../AGENTS.md)。

## 从一个样本到一次可复现的交付

### 1　确定脚本之间传什么

先在纸上走一遍原始输入到预测的路径。训练可以看标签，预测端只能看约定的输入和训练产物。评估端通过稳定标识与留出的标签配对。行号仅在文件顺序被保存并可核验时才可靠。若两次读取排序不同，长度相等也可能把标签配错。

| 位置 | 应说明的内容 | 可观察的失败 |
|---|---|---|
| `configs/baseline.json` | 数据版本、样本上限、种子 42、超参数、预处理和阈值规则 | 默认值覆盖了命令行 |
| `src/` | 读取与校验、划分、特征转换、模型、指标 | 预测时重新拟合或重复归一化 |
| `tests/` | 小样本构造器、手算预期、异常输入、新进程重载 | 只有当前 Notebook 的变量还在时才成功 |
| `artifacts/` | 每次运行单独存放配置快照、划分、标签顺序、模型、指标与预测 | 新旧模型共用错误的类别表 |
| `reports/experiment_report.md` | 实验问题、控制变量、结果、失败原因与限制 | 无法从记录重建比较条件 |

### 2　先验证一个关键假设

下面故意打乱预测顺序。先猜直接按位置计算会得到多少，再核对。这里每个样本只有一条结果，检测和推荐等一对多任务要先确定分组键与匹配规则。

```python
import pandas as pd

truth = pd.DataFrame({"id": [7, 9, 8], "y": [1, 0, 0]})
pred = pd.DataFrame({"id": [9, 8, 7], "p": [0, 0, 1]})
print("直接按位置", (truth.y == pred.p).mean())
pairs = truth.merge(pred, on="id", how="outer", validate="one_to_one", indicator=True)
assert pairs.id.notna().all() and pairs["_merge"].eq("both").all()
print("按标识配对", (pairs.y == pairs.p).mean())
```

只用内连接可能悄悄丢掉没有预测的困难样本。尝试去掉一行预测，再重复一个标识，分别记录失败位置。正式输入校验应显式报错，断言用于测试和教学。

### 3　按顺序扩大实验

1. **手算样本**　先定义输出形状、单位、类别顺序、空输入与边界规则，用一个可手算的例子锁定指标。离线测试不读取真实缓存。
2. **小批量训练**　从合成数据走通训练到评估。可学习的小批次仍无法拟合时，先查标签与损失、梯度和更新，再考虑扩大网络。树模型等按小规模训练子集整体拟合。
3. **进程隔离**　让训练进程退出，独立运行预测。测试用临时目录、固定输入、显式配置与退出码检验。通过后才使用正式数据训练并做验证对照。
4. **单变量实验**　写下预期、对照组与实验组唯一差异、固定项、可能否定预期的证据。在验证集选定方案，冻结配置后报告测试指标。故障注入用副本，保留原始基线。
5. **复盘**　以下表格可用于报告。写清失败案例属于数据问题、模型能力还是评估实现，列出尚不能确定的原因。

| 运行标识 | 唯一变化 | 数据划分与样本数 | 验证主指标 | 错误切片与分母 | CPU 耗时中位数 | 结论与限制 |
|---|---|---|---|---|---|---|
| 对照组 | | | | | | |
| 实验组 | | | | | | |

### 4　工程阶段独立考核

必修第四项完成后，从一个必修项目取一份不含答案的原始输入和一份已保存的模型。先独立写出所需文件、预测约定、验证方案与失败判据。在新进程中从原始输入复现一次预测，用独立证据核对输出，解释一次输入异常如何被发现。提交命令、环境、证据与结论后再复盘。选修综合交付另考查批量运行、漂移与回退。

## 补充实验　如何证明重载后仍能独立预测

先在任一工程项目根目录运行下面的例子。它只用四行合成数据，使用项目的 Python 3.11 环境。这里把标准化和回归一起保存，临时文件在 `artifacts/` 下，实验结束自动清理。只重载实验自己写出的文件。

同一进程内即使漏存了标准化器，也可能碰巧还能访问训练时的变量。新进程只有输入、文件路径和已安装的依赖，能把这类隐式依赖暴露出来。先预测原始输入 15 和 35，再让另一个进程从文件恢复处理过程。

```python
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import joblib
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

x = np.array([[10.], [20.], [30.], [40.]])
y = np.array([3., 5., 7., 9.])
model = make_pipeline(StandardScaler(), LinearRegression()).fit(x, y)
query = [[15.], [35.]]
expected = model.predict(query)

# 这段代码运行在新的解释器中。标准输出只传 JSON，便于检查。
reader = """
import json, joblib, sys
pipe = joblib.load(sys.argv[1])
rows = json.loads(sys.argv[2])
print(json.dumps(pipe.predict(rows).tolist()))
"""
root = Path("artifacts")
root.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=root) as tmp:
    path = Path(tmp).resolve() / "toy.joblib"
    joblib.dump(model, path)
    result = subprocess.run(
        [sys.executable, "-c", reader, str(path), json.dumps(query)],
        cwd=tmp, capture_output=True, text=True, check=True, timeout=60)
    observed = json.loads(result.stdout)
    np.testing.assert_allclose(observed, expected, rtol=1e-7, atol=1e-9)
    np.testing.assert_allclose(observed, [4., 8.], atol=1e-9)
    print("重载预测", observed)
```

两次核对回答不同的问题。第一次检验保存前后是否一致，第二次用手算直线检查结果本身。若训练和推理都用了错误的单位，只做第一次仍可能通过。比较浮点数时，允许的差距按绝对容差加相对容差乘参考值绝对值计算，接近零时尤其需要绝对容差。

### 把这个实验迁移到离线测试

- 先写预期。若只保存最后的回归器，新进程还能运行吗？哪条断言能发现不一致？在副本上验证，再恢复完整流程。
- 在 `tests/test_reload.py` 中用 `unittest.TestCase` 的 `test_` 方法组织测试。用临时目录隔离每次运行，显式传入测试路径，检查生成文件、行数、列名和预测值。出错时读子进程的退出码与标准错误。
- 将内嵌读文件代码逐步替换为项目的真实预测入口。示例用命令行传几个数字，图片与批量表格应通过文件路径交接。新增缺列、损坏文件等用例，验证失败时不会把旧结果误当作本次输出。
- 离线集成测试检查小数据流程能否跑通。正式指标要在任务书规定的划分和样本量下另行测量。

## 进阶选修

选修前置与验收见[大纲 3.5](../Syllabus.md)。前四项优先，后四项为小规模专题实验。合成数据均用种子 42。外部数据和预训练权重在项目启动时分别核对使用条款，记录来源及限制。

| 项目 | 学习任务 | 故障排查 |
|---|---|---|
| [E04-05 房价回归](05_house_prices/README.md) | Ames Housing 子集，岭回归与树模型 | 高价段误差集中 |
| [E04-06 异常检测](06_anomaly_detection/README.md) | 合成监控序列，Isolation Forest 与滑动统计量 | 阈值在正常波动时频繁报警 |
| [E04-07 需求预测](07_demand_forecasting/README.md) | Bike Sharing 小时数据，滞后特征与树模型 | 离线分数异常高 |
| [E04-08 综合工程交付](08_capstone/README.md) | 复用一个已完成项目，独立设计本地批处理流程 | 输入漂移导致指标退化 |
| [E04-09 文本分类](09_text_classification/README.md) | 20 Newsgroups 子集，TF-IDF 与朴素贝叶斯 | 重复邮件污染验证集 |
| [E04-10 推荐系统](10_recommendation/README.md) | MovieLens 100K 子集，物品协同过滤 | 新用户无候选 |
| [E04-11 真实图像分类](11_image_classification/README.md) | 小型公开图像子集，冻结轻量 CNN 主干 | 微调后验证指标下降 |
| [E04-12 目标检测](12_object_detection/README.md) | 合成多目标图，候选块分类、框回归与 NMS | 同一目标出现多个框 |
