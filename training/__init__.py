"""
训练模块
提供YOLOv8模型训练、超参数调优和验证功能
"""

from .scripts.train_yolo import train_yolo_model
from .scripts.hyperparameter_tuning import hyperparameter_tuning
from .scripts.model_validation import validate_model

__version__ = "1.0.0"
