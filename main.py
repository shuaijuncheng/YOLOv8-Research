"""
重构后的项目主入口
YOLOv8 研究项目 - 分离式架构
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 添加各个模块到Python路径
sys.path.insert(0, str(project_root / "analysis"))
sys.path.insert(0, str(project_root / "training"))
sys.path.insert(0, str(project_root / "models"))
sys.path.insert(0, str(project_root / "utils"))

# 导入各个模块
try:
    # 数据管理模块
    import fiftyone as fo
    print("✅ FiftyOne 数据管理模块加载成功")
except ImportError as e:
    print(f"❌ FiftyOne 数据管理模块加载失败: {e}")

try:
    # 训练模块
    from training import train_yolo_model, hyperparameter_tuning, validate_model
    print("✅ 训练模块加载成功")
except ImportError as e:
    print(f"❌ 训练模块加载失败: {e}")

try:
    # 模型管理模块
    from models import ModelManager
    print("✅ 模型管理模块加载成功")
except ImportError as e:
    print(f"❌ 模型管理模块加载失败: {e}")

def main():
    """主函数"""
    print("=" * 60)
    print("YOLOv8 研究项目 - 分离式架构")
    print("=" * 60)
    print()
    print("项目结构:")
    print("├── data/                    # 数据集")
    print("├── models/                  # 模型相关")
    print("├── training/                # 训练相关")
    print("├── analysis/                # 分析工具")
    print("│   ├── fiftyone/            # FiftyOne数据集管理")
    print("│   ├── evaluation/          # 评估脚本")
    print("│   └── visualization/       # 可视化工具")
    print("├── experiments/             # 实验记录")
    print("└── utils/                   # 工具函数")
    print()
    print("可用功能:")
    print("1. 数据集管理 (FiftyOne)")
    print("2. 模型训练 (YOLOv8)")
    print("3. 模型评估")
    print("4. 结果可视化")
    print("5. 实验管理")
    print()
    print("使用示例:")
    print("  python -c \"from main import *; train_yolo_model()\"")
    print("  python -c \"from main import *; ModelManager().list_models()\"")

if __name__ == "__main__":
    main()

