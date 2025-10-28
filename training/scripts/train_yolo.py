"""
YOLOv8 训练脚本
用于训练YOLOv8模型
"""

import os
import sys
from ultralytics import YOLO
import yaml

def train_yolo_model(config_path, data_path, model_name="yolov8n.pt", test_data_path=None):
    """
    训练YOLOv8模型
    
    Args:
        config_path: 训练配置文件路径
        data_path: 数据集配置文件路径
        model_name: 模型名称
        test_data_path: 测试数据集路径（可选）
    """
    print(f"开始训练 {model_name} 模型...")
    print(f"配置文件: {config_path}")
    print(f"数据集配置: {data_path}")
    
    # 加载模型
    model = YOLO(model_name)
    
    # 训练模型
    results = model.train(
        data=data_path,
        epochs=100,
        imgsz=640,
        batch=16,
        device='cpu',  # 如果有GPU可以改为'cuda'
        project='training/runs',
        name='train'
    )
    
    print("训练完成！")
    
    # 如果有测试集，进行测试评估
    if test_data_path and os.path.exists(test_data_path):
        print(f"\n开始测试评估...")
        print(f"测试数据集: {test_data_path}")
        
        # 在测试集上评估模型
        test_results = model.val(data=test_data_path)
        print(f"测试集 mAP50: {test_results.box.map50:.4f}")
        print(f"测试集 mAP50-95: {test_results.box.map:.4f}")
        print("✅ 测试评估完成！")
    
    return results

def main():
    """主函数"""
    # 默认配置
    config_path = "training/configs/yolo_configs/default.yaml"
    data_path = "data/datasets/my_dataset/dataset.yaml"
    
    # 检查文件是否存在
    if not os.path.exists(data_path):
        print(f"错误: 数据集配置文件不存在: {data_path}")
        print("请确保数据集已正确配置")
        return
    
    # 检查是否有测试集
    test_data_path = None
    if os.path.exists("data/my_dataset_split"):
        test_data_path = "data/my_dataset_split/dataset.yaml"
        print("发现测试集，将在训练后进行测试评估")
    
    # 开始训练
    try:
        results = train_yolo_model(config_path, data_path, test_data_path=test_data_path)
        print("训练成功完成！")
    except Exception as e:
        print(f"训练过程中出现错误: {e}")

if __name__ == "__main__":
    main()

