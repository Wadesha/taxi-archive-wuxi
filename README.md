# taxi-archive-wuxi · 无锡市出租车轨迹全量数据归档

本仓库存放**无锡市出租车轨迹全量数据（31 天，2020-07-18 ~ 2020-08-17）**，是与站点仓库 `taxi`、
北京+深圳仓库 `taxi-archive` **分离**的独立数据仓库。

> 为什么单独成库：无锡数据解包后约 **3.1 GB**，三城全量若合并将超 GitHub 单仓库 ~5 GB 硬封顶，
> 无法推送。故无锡独占一库，确保每库都在限制内。

## 目录结构

```
taxi-archive-wuxi/
├── README.md
├── reassemble.py            # 把分片 (.partNN.csv) 还原为完整按天 csv
├── 20200718.part01.csv
├── 20200718.part02.csv
├── 20200719.part01.csv
├── ...
└── 20200817.part03.csv      # 共 31 天 × 2~3 片 = 92 个分片
```

## 字段说明（10 维，含 IMU 惯性信号）

```
id<TAB>,gps_time,lon,lat,height(米),speed(速度),direction(方向),
vertical_acceleration(垂向加速度),lateral_acceleration(横向加速度),
longitudinal_acceleration(纵向加速度),yaw_rate(横摆角速度)
```

- 首列 `id` 后带制表符（TAB）分隔，解析时需注意。
- `direction`：行驶方向编码（121 表示行驶中；静止车辆该字段及多个 IMU 字段为常数占位，使用时应甄别）。
- IMU 三轴加速度 + 横摆角速度：来自车载惯性测量单元，反映车辆动力学状态。

## 为什么分片

无锡单日 CSV 约 85–113 MB，已统一切成 **<50 MB** 分片，每片**自带表头、可独立读取**，
规避 GitHub 单文件 100 MB 硬上限与 50 MB 警告线。

## 重组为完整按天 CSV

```bash
python reassemble.py 20200718   # -> 20200718.csv
python reassemble.py 20200817   # -> 20200817.csv
```

或手动（以 20200718 为例）：
```bash
head -1 20200718.part01.csv > 20200718.csv
tail -n +2 20200718.part01.csv >> 20200718.csv
tail -n +2 20200718.part02.csv >> 20200718.csv
```

## 体积与 GitHub 限制

| 项 | 数值 |
|----|------|
| 本仓库总体积 | ~3.1 GB |
| 单文件最大 | <50 MB（无警告、无拒绝） |
| GitHub 单仓库硬封顶 | ~5 GB（本仓 3.1 GB，可推送） |

## 数据与许可

无锡市出租车 GPS + IMU 采样（2020-07~08）。仅用于研究与教学演示。
