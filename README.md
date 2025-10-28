# FiftyOne + YOLOv8 目标检测研究项目

基于FiftyOne数据管理和YOLOv8目标检测的完整研究框架，专为毕业论文和学术研究设计。

## 🌟 项目特色

- **🔧 模块化设计**: 分离式架构，便于维护和扩展
- **📊 完整工作流**: 从数据管理到模型训练再到结果分析
- **🎯 研究导向**: 专为学术研究和论文写作设计
- **🚀 快速上手**: 提供详细的示例和文档
- **📈 可视化分析**: 丰富的图表和错误分析工具

## 📁 项目结构

```
fiftyone-minimal/
├── 📊 data/                          # 数据集管理
│   ├── my_dataset/                   # 自定义数据集
│   │   ├── dataset.yaml             # 数据集配置 ⭐
│   │   ├── images/                  # 图像文件
│   │   │   ├── train/               # 训练图像
│   │   │   ├── val/                 # 验证图像
│   │   │   └── test/                # 测试图像
│   │   └── labels/                  # YOLO格式标注
│   │       ├── train/               # 训练标注
│   │       ├── val/                 # 验证标注
│   │       └── test/                # 测试标注
│   ├── split_dataset.py             # 数据集划分工具
│   └── README.md                    # 数据管理说明
├── 🤖 models/                        # 模型管理
│   ├── model_manager.py             # 模型管理器
│   ├── pretrained/                  # 预训练模型
│   └── trained/                     # 训练好的模型
├── 🏃 training/                      # 训练相关
│   ├── scripts/
│   │   └── train_yolo.py            # YOLOv8训练脚本
│   └── configs/
│       └── yolo_configs/
│           ├── default.yaml         # 默认训练配置
│           └── model_architectures.py # 模型架构配置
├── 📈 analysis/                      # 数据分析
│   └── fiftyone/                    # FiftyOne数据集管理
├── 🚀 quick_start.py                 # 快速入门示例
├── 🎯 main.py                       # 主入口文件
└── 📖 README.md                     # 项目说明
```

## 🚀 快速开始

### 1. 环境准备

```bash
# 安装依赖
pip install ultralytics fiftyone matplotlib plotly

# 或者使用requirements.txt（如果存在）
pip install -r requirements.txt
```

### 2. 运行快速示例

```bash
# 运行快速入门示例（推荐首次使用）
python quick_start.py

# 运行主程序
python main.py
```

### 3. 准备自己的数据集

```bash
# 1. 将数据放入 data/my_dataset/ 目录
# 2. 配置 dataset.yaml 文件
# 3. 运行数据集划分（可选）
python data/split_dataset.py --source data/my_dataset --output data/my_dataset_split
```

## 💡 使用示例

### 基础工作流

```python
import fiftyone as fo
from ultralytics import YOLO

# 1. 加载数据集
dataset = fo.load_dataset("my_dataset")

# 2. 加载模型并推理
model = YOLO("yolov8n.pt")
dataset.apply_model(model, label_field="predictions")

# 3. 评估模型
results = dataset.evaluate_detections(
    "predictions",
    gt_field="ground_truth",
    eval_key="eval"
)
print(f"mAP: {results.mAP():.4f}")
```

### 模型训练

```python
from training.scripts.train_yolo import train_yolo_model

# 训练YOLOv8模型
results = train_yolo_model(
    config_path="training/configs/yolo_configs/default.yaml",
    data_path="data/my_dataset/dataset.yaml"
)
```

### 模型管理

```python
from models.model_manager import ModelManager

# 创建模型管理器
manager = ModelManager()

# 下载预训练模型
manager.download_pretrained_model("yolov8n.pt")

# 列出所有模型
manager.list_models()
```

## 🔧 配置说明

### 数据集配置 (data/my_dataset/dataset.yaml)

```yaml
path: ./data/my_dataset
train: images/train
val: images/val
test: images/test  # 可选
nc: 4  # 类别数量
names:
  0: person
  1: car
  2: dog
  3: cat
```

### 训练配置 (training/configs/yolo_configs/default.yaml)

```yaml
# 模型配置
model: yolov8n.pt  # 可选: yolov8n.pt, yolov8s.pt, yolov8m.pt, yolov8l.pt, yolov8x.pt

# 训练参数
epochs: 100
imgsz: 640
batch: 16
device: cpu  # 可选: cpu, cuda, 0, 1, 2, 3...

# 优化器配置
optimizer: SGD
lr0: 0.01
momentum: 0.937
weight_decay: 0.0005
```

## 📈 实验流程

### 1. 数据准备阶段
- 收集和整理图像数据
- 进行数据标注（YOLO格式）
- 配置 `dataset.yaml` 文件
- 使用 `split_dataset.py` 划分数据集

### 2. 模型训练阶段
- 选择合适的YOLOv8模型架构
- 调整训练参数
- 运行训练脚本
- 监控训练过程

### 3. 结果分析阶段
- 使用FiftyOne进行可视化分析
- 评估模型性能指标
- 进行错误分析
- 生成实验报告

## 🛠️ 高级功能

### 数据集划分工具

```bash
# 按默认比例划分（70%训练，15%验证，15%测试）
python data/split_dataset.py

# 自定义划分比例
python data/split_dataset.py --train-ratio 0.8 --val-ratio 0.1 --test-ratio 0.1
```

### 多模型对比

```python
# 在quick_start.py中运行示例3
python quick_start.py
# 选择选项3进行多模型对比
```

### 错误分析

```python
# 在quick_start.py中运行示例4
python quick_start.py
# 选择选项4进行错误分析
```

## 📊 输出结果

训练和实验会产生以下输出：

- **模型文件**: `models/trained/` 和 `runs/`
- **可视化结果**: `output/annotated/`
- **评估报告**: `output/results/`
- **训练日志**: `runs/train/`

## 🔍 故障排除

### 常见问题

1. **FiftyOne导入失败**
   ```bash
   pip install fiftyone
   ```

2. **YOLOv8模型下载失败**
   - 检查网络连接
   - 使用代理或镜像源

3. **数据集路径错误**
   - 确保 `dataset.yaml` 中的路径正确
   - 使用相对路径

4. **内存不足**
   - 减少 `batch_size`
   - 使用更小的模型（yolov8n）

## 📚 文档资源

- [FiftyOne官方文档](https://voxel51.com/docs/fiftyone/)
- [YOLOv8官方文档](https://docs.ultralytics.com/)
- [项目数据管理说明](data/README.md)

## 🤝 贡献指南

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 发起 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

---

**项目用途**: 毕业论文研究  
**版本**: v2.0 - 完整版  
**适用于**: YOLOv8 + FiftyOne 目标检测研究  
**最后更新**: 2025年1月28日