# 数据集划分使用说明

## 概述

本项目现在支持将数据集划分为训练集(train)、验证集(val)和测试集(test)三个部分，这是机器学习的最佳实践。

## 目录结构

```
data/
├── my_dataset/                    # 原始数据集
│   ├── dataset.yaml              # 原始数据集配置
│   ├── images/
│   │   ├── train/               # 训练图片
│   │   ├── val/                 # 验证图片
│   │   └── test/                # 测试图片（新增）
│   └── labels/
│       ├── train/               # 训练标签
│       ├── val/                 # 验证标签
│       └── test/                # 测试标签（新增）
├── my_dataset_split/             # 划分后的数据集
│   ├── dataset.yaml             # 划分后数据集配置
│   ├── images/
│   │   ├── train/
│   │   ├── val/
│   │   └── test/
│   └── labels/
│       ├── train/
│       ├── val/
│       └── test/
└── split_dataset.py             # 数据划分脚本
```

## 使用方法

### 1. 数据划分

如果您有原始数据需要划分，使用以下命令：

```bash
# 基本用法（使用默认比例：70% 训练，15% 验证，15% 测试）
python data/split_dataset.py

# 自定义比例
python data/split_dataset.py --train-ratio 0.8 --val-ratio 0.1 --test-ratio 0.1

# 指定源目录和输出目录
python data/split_dataset.py --source data/raw_data --output data/my_dataset_split

# 设置随机种子（确保可重复性）
python data/split_dataset.py --seed 123
```

### 2. 训练模型

训练脚本已更新，支持自动检测测试集：

```bash
# 训练模型（会自动检测并使用测试集进行评估）
python training/scripts/train_yolo.py
```

### 3. 参数说明

#### split_dataset.py 参数

- `--source, -s`: 源数据目录路径（默认: data/my_dataset）
- `--output, -o`: 输出目录路径（默认: data/my_dataset_split）
- `--train-ratio`: 训练集比例（默认: 0.7）
- `--val-ratio`: 验证集比例（默认: 0.15）
- `--test-ratio`: 测试集比例（默认: 0.15）
- `--seed`: 随机种子（默认: 42）

## 数据集划分的重要性

### 为什么需要三个集合？

1. **训练集 (Training Set)**
   - 用于模型训练
   - 通常占总数据的70-80%

2. **验证集 (Validation Set)**
   - 用于超参数调优和模型选择
   - 用于早停（early stopping）
   - 通常占总数据的10-15%

3. **测试集 (Test Set)**
   - 用于最终性能评估
   - 在整个训练过程中都不应该被查看
   - 提供模型在真实场景下的无偏估计
   - 通常占总数据的10-15%

### 最佳实践

1. **随机划分**：确保数据是随机划分的，避免时间偏差
2. **保持平衡**：每个集合中各类别的比例应该相似
3. **严格隔离**：测试集在整个训练过程中都不应该被使用
4. **固定种子**：使用固定的随机种子确保可重复性

## 注意事项

1. 确保原始数据目录中包含 `images/` 和 `labels/` 子目录
2. 图片文件和对应的标签文件应该有相同的基础文件名
3. 支持的图片格式：.jpg, .jpeg, .png, .bmp, .tiff, .tif
4. 标签文件应该是YOLO格式的.txt文件

## 示例工作流

```bash
# 1. 准备原始数据（放在 data/raw_data/ 目录下）
# 2. 划分数据集
python data/split_dataset.py --source data/raw_data --output data/my_dataset_split

# 3. 训练模型
python training/scripts/train_yolo.py

# 4. 查看结果
# 训练结果会保存在 training/runs/ 目录下
# 测试集评估结果会在训练完成后显示
```

## 故障排除

### 常见问题

1. **找不到图片文件**
   - 检查图片文件是否在正确的目录中
   - 确认图片格式是否支持

2. **找不到标签文件**
   - 确保标签文件与图片文件有相同的基础文件名
   - 检查标签文件是否为.txt格式

3. **比例总和不为1**
   - 确保train_ratio + val_ratio + test_ratio = 1.0

4. **训练脚本找不到测试集**
   - 确保已运行数据划分脚本
   - 检查 data/my_dataset_split/ 目录是否存在
