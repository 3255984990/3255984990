# MIT-BIH 连续 ECG 的 QRS/R 峰检测（MATLAB 综合大作业 · 任务 A）

## 提交内容

- `src/`：MATLAB 源代码
  - `qrsDetect.m`：QRS 检测函数（题目指定接口 `[rLocs,debug] = qrsDetect(ecg,Fs,params)`）
  - `qrsDefaultParams.m`：默认参数（所有时间参数单位为秒）
  - `qrsEvaluate.m`：±150 ms 一对一匹配，计算 Se / PPV / DER
  - `mitdbReadRecord.m`：读取 MIT-BIH `.hea` / `.dat`（format 212）
  - `mitdbReadAnnotations.m`：读取 `.atr` 专家标注
  - `runQRSAssignment.m`：一键运行全部记录、输出指标和图表
- `data/mitdb/`：17 条 MIT-BIH 记录（`.dat` / `.hea` / `.atr`）
- `results/`：测试集/开发集逐记录指标 CSV、汇总 MAT、报告用图
- `report/`：结果报告（DOCX 与 PDF）
- `README.md`：本文件

## 运行环境

- MATLAB R2022b
- Signal Processing Toolbox（只用到 `butter` 和 `filtfilt` 做通用带通滤波）

## 复现方法

在 MATLAB 中把当前目录切换到 `src`，执行：

```matlab
runQRSAssignment
```

脚本会读取开发集 8 条、测试集 6 条记录，使用同一组固定参数完成检测和评价，并重新生成 `results/` 下的 CSV、MAT 和 PNG。测试集结果见 `results/test_metrics.csv` 与报告表 3。

如只测单条记录：

```matlab
addpath('src');
[ecg, Fs, info] = mitdbReadRecord('data/mitdb/100');
ann = mitdbReadAnnotations('data/mitdb/100.atr');
refLocs = ann.samples(ann.isQrs) + 1;   % WFDB 0-based -> MATLAB 1-based
[rLocs, debug] = qrsDetect(ecg, Fs, qrsDefaultParams());
[m, matchInfo] = qrsEvaluate(rLocs, refLocs, Fs, 0.15);
```

## 主要结果（测试集，微平均）

| 指标 | 数值 |
|---|---|
| Se | 99.90% |
| PPV | 99.77% |
| DER | 0.33% |

逐记录指标、图与算法说明见 `report/MITBIH_QRS检测_结果报告.docx`（或同名 PDF）。
