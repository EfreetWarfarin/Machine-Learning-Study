# E04-09 文本分类

进阶选修，预计 8 学时。前置模块为 ML02-07。

## 任务与数据

20 Newsgroups 子集，TF-IDF 与朴素贝叶斯。启动时先核对发布方、版本、许可与引用要求，记录在本页后再下载。默认不再分发。

选四个类别，每类最多 300 篇，保留官方训练与测试边界。去重后只在训练文本拟合词表。

## 实验与验收

- 比较保留与移除邮件头的验证结果，检查模型对发件人标识的依赖。
- 去除邮件头后比较宏 F1，检查重复文本泄漏。
- 按[工程指南](../README.md)提交对照实验、故障复现与修复证据，验证离线测试和模型重载一致性。

## 项目讲义

**前置检查**　某个群组总有同一位发件人，随机划分后模型会学到主题还是身份？怎样设计对照来区分两种可能？

![文本如何变成固定列](flow.svg)

保持词表不变，移除邮件头后比较同一正文的分数，排查来源线索。



### 从单词计数到分类概率

词袋模型保留词频而丢弃词序。TF-IDF 用文档内词频乘以逆文档频率，降低常见词的影响。默认平滑形式为 log((1+文档数)/(1+含该词的文档数))+1，再把每行缩放为单位二范数。词表和频率都只从训练文本拟合。

多项式朴素贝叶斯假定给定类别后各次词项抽取条件独立。把类别先验的对数与各词特征值乘以对应类别下词概率对数的和相加，选得分最高的类别。平滑给未出现过的词保留非零概率。TF-IDF 是非负实数权重，使用它是对计数模型的实践扩展。引用、签名与主题名可能直接暴露类别。

### 离线小实验

```python
from sklearn.feature_extraction.text import TfidfVectorizer
docs = ["orbit moon", "orbit launch", "team match"]
vectorizer = TfidfVectorizer().fit(docs)
print(vectorizer.get_feature_names_out(), vectorizer.idf_)
queries = vectorizer.transform(["orbit comet", "comet"])
print(queries.toarray())
assert queries[1].nnz == 0
```

只有新词的输入会变为零向量。在只有类别先验提供信息时，仍可能输出看似确定的类别。统计零向量比例，检查主题词和发件人是否混入重要词项。真实文本不必转成稠密矩阵。

### 从示例到项目

1. 先登记四个类别、抽样顺序和每类上限。保持官方边界，在训练部分留验证集。按去头后的规范化正文识别重复，跨官方边界冲突时移除训练侧副本并报告数量。两组实验使用完全相同的文档标识。
2. 固定验证划分、分词器与平滑参数，只改变是否去头。两组各自拟合词表与 IDF。核对是否仍有转发引用、签名或地址等捷径。
3. 推理输入为标识与原始文本，输出主题类别。逐类计算 F1，再对固定四类等权平均。给出空类处理、每类支持数及混淆对。
4. 用自造邮件测试空正文、仅未知词、大小写重复、换行格式和冲突标签。报告中不复制真实邮件、姓名或地址。

### 迁移与验收

把验证场景改为新发件人的来信，设计按发件人或主题串分组的方案。说明为何正文去重后仍可能泄漏，并提交有头与去头的宏 F1 和重复率证据。

按[统一验收流程](../README.md)保存实验与排错证据。项目总结留到实践通过、学习者确认完成后复盘。

## 启动项目时实现

创建 `src/`、`tests/`、`configs/`、`reports/`。原始数据放在 `data/raw/`，处理结果和示例输入放在 `data/processed/`，模型和预测放在 `artifacts/`。以下为待实现接口，请在项目实践时实现并验证。

```powershell
python3.11 train.py --config configs/baseline.json --data-dir data --artifact-dir artifacts --seed 42
python3.11 evaluate.py --data-dir data --artifact-dir artifacts
python3.11 predict.py --artifact-dir artifacts --input data/processed/messages.csv --output artifacts/labels.csv
python3.11 -m unittest discover -s tests -v
```
