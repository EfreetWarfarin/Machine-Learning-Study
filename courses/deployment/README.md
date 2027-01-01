# 模型部署与服务化

[总大纲](../../Syllabus.md) · [本课进度](study_log.md) · [视频分析项目](../../projects/video_analytics/README.md) · [独立复测](../../assessments/README.md)

三份讲义分别检验输出一致性、容量和恢复能力。每次只改一个变量。先写预期、失败判据，再独立编写脚本和回归测试。已有模型只需训练一次，后续沿用同一份有版本记录的实验产物。

**环境与依赖**　使用 Python 3.11、CPU、种子 42 和本地固定输入。D01 单独安装[示例依赖](requirements.txt)，只沿用原课的 NumPy 与 PyTorch 版本。D02、D03 示例仅用标准库。D02 记录所用测量工具。D03 可用标准库本地假接口。未验证的组合不标注为已支持，不改原课依赖。模型、性能原始记录及预测存入各实验的 `artifacts/`，报告只提交汇总和复现方法。离线测试不访问外部服务。

## 示例环境

从本目录执行。首次安装需要联网或本地 wheel 仓库。以下为 Windows PowerShell，若虚拟环境生成的是 python.exe，按实际文件名替换。激活后确认解释器路径属于 .venv。

```powershell
python3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python3.11 -c "import sys; print(sys.executable)"
python3.11 -m pip install -r requirements.txt
python3.11 -m unittest discover -s tests -v
```

各讲命令均使用上述环境。D01 示例直接在内存中交换模型，不保存权重。


<a id="d01"></a>

- [D01　导出与一致性](d01_export/README.md) · 6 学时

<a id="d02"></a>

- [D02　性能与资源](d02_performance/README.md) · 6 学时

<a id="d03"></a>

- [D03　服务交付](d03_service/README.md) · 8 学时
