# 📁 项目目录结构说明

## 🎯 目录用途

### 📊 `data/` - 数据集存放目录
```
data/
├── my_dataset/              # 您的自定义数据集
│   ├── dataset.yaml         # 数据集配置文件 ⭐
│   ├── images/              # 图像文件
│   │   ├── train/           # 训练图像
│   │   └── val/             # 验证图像
│   └── labels/              # 标注文件（YOLO格式）
│       ├── train/           # 训练标注
│       └── val/             # 验证标注
├── coco/                    # COCO数据集
└── custom/                  # 其他自定义数据集
```

### 📤 `output/` - 输出结果目录
```
output/
├── annotated/               # 标注可视化结果
├── models/                  # 训练好的模型文件
├── results/                 # 评估结果和报告
└── plots/                   # 图表和可视化
```

### 🏃 `runs/` - YOLOv8训练输出
```
runs/
├── detect/                  # 检测任务输出
├── train/                   # 训练过程输出
└── val/                     # 验证过程输出
```

## 🚀 使用指南

### 1. 准备数据集
1. 将您的图像文件放入 `data/my_dataset/images/train/` 和 `data/my_dataset/images/val/`
2. 将对应的标注文件（.txt格式）放入 `data/my_dataset/labels/train/` 和 `data/my_dataset/labels/val/`
3. 修改 `data/my_dataset/dataset.yaml` 中的类别信息

### 2. 运行实验
```bash
# 运行快速入门示例
python quick_start.py

# 运行安装测试
python test_installation.py
```

### 3. 查看结果
- 标注可视化结果：`output/annotated/`
- 训练好的模型：`output/models/`
- 评估结果：`output/results/`
- 训练日志：`runs/`

## 📝 数据集格式要求

### YOLO格式标注文件
每个图像对应一个同名的.txt文件，格式如下：
```
class_id center_x center_y width height
0 0.5 0.5 0.3 0.4
1 0.2 0.3 0.1 0.2
```
- 所有坐标值都是相对坐标（0-1之间）
- class_id 对应 dataset.yaml 中的类别索引

### dataset.yaml 配置
```yaml
path: ./data/my_dataset
train: images/train
val: images/val
nc: 4  # 类别数量
names:
  0: person
  1: car
  2: dog
  3: cat
```

## 💡 提示

1. **相对路径**：所有路径都使用相对路径，便于项目迁移
2. **版本管理**：建议将 `data/` 和 `output/` 添加到 `.gitignore`
3. **备份**：定期备份重要的数据集和模型
4. **清理**：定期清理 `runs/` 目录中的旧训练日志

---
**创建时间**: 2025年1月28日  
**版本**: v1.0  
**适用于**: FiftyOne + YOLOv8 实验环境
