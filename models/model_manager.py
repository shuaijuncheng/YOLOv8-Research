"""
模型管理工具
用于管理预训练模型和训练好的模型
"""

import os
import shutil
from pathlib import Path
from ultralytics import YOLO
import yaml

class ModelManager:
    """模型管理器"""
    
    def __init__(self, pretrained_dir="models/pretrained", trained_dir="models/trained"):
        self.pretrained_dir = Path(pretrained_dir)
        self.trained_dir = Path(trained_dir)
        
        # 创建目录
        self.pretrained_dir.mkdir(parents=True, exist_ok=True)
        self.trained_dir.mkdir(parents=True, exist_ok=True)
    
    def download_pretrained_model(self, model_name="yolov8n.pt"):
        """
        下载预训练模型
        
        Args:
            model_name: 模型名称
        """
        print(f"下载预训练模型: {model_name}")
        
        try:
            # 使用YOLO下载模型
            model = YOLO(model_name)
            
            # 获取模型路径
            model_path = model.ckpt_path
            
            # 复制到预训练模型目录
            dest_path = self.pretrained_dir / model_name
            shutil.copy2(model_path, dest_path)
            
            print(f"模型已保存到: {dest_path}")
            return str(dest_path)
            
        except Exception as e:
            print(f"下载模型失败: {e}")
            return None
    
    def save_trained_model(self, model_path, experiment_name):
        """
        保存训练好的模型
        
        Args:
            model_path: 训练好的模型路径
            experiment_name: 实验名称
        """
        print(f"保存训练好的模型: {experiment_name}")
        
        try:
            # 创建实验目录
            exp_dir = self.trained_dir / experiment_name
            exp_dir.mkdir(parents=True, exist_ok=True)
            
            # 复制模型文件
            if os.path.isfile(model_path):
                dest_path = exp_dir / os.path.basename(model_path)
                shutil.copy2(model_path, dest_path)
                print(f"模型已保存到: {dest_path}")
            else:
                print(f"模型文件不存在: {model_path}")
                
        except Exception as e:
            print(f"保存模型失败: {e}")
    
    def list_models(self):
        """列出所有模型"""
        print("\n预训练模型:")
        for model_file in self.pretrained_dir.glob("*.pt"):
            print(f"  - {model_file.name}")
        
        print("\n训练好的模型:")
        for exp_dir in self.trained_dir.iterdir():
            if exp_dir.is_dir():
                print(f"  - {exp_dir.name}/")
                for model_file in exp_dir.glob("*.pt"):
                    print(f"    - {model_file.name}")
    
    def load_model(self, model_path):
        """
        加载模型
        
        Args:
            model_path: 模型路径
        """
        try:
            model = YOLO(model_path)
            print(f"模型加载成功: {model_path}")
            return model
        except Exception as e:
            print(f"模型加载失败: {e}")
            return None

def main():
    """主函数"""
    manager = ModelManager()
    
    # 下载预训练模型
    print("下载YOLOv8预训练模型...")
    manager.download_pretrained_model("yolov8n.pt")
    manager.download_pretrained_model("yolov8s.pt")
    manager.download_pretrained_model("yolov8m.pt")
    
    # 列出所有模型
    manager.list_models()

if __name__ == "__main__":
    main()

