# YOLOv8 模型架构配置

# YOLOv8n 配置 (Nano - 最小最快)
yolov8n_config = {
    "model_name": "yolov8n",
    "description": "YOLOv8 Nano - 最小最快的模型",
    "parameters": {
        "depth_multiple": 0.33,
        "width_multiple": 0.25,
        "max_channels": 1024,
        "backbone": [
            [-1, 1, "Conv", [64, 3, 2]],
            [-1, 1, "Conv", [128, 3, 2]],
            [-1, 2, "C2f", [128, True]],
            [-1, 1, "Conv", [256, 3, 2]],
            [-1, 2, "C2f", [256, True]],
            [-1, 1, "Conv", [512, 3, 2]],
            [-1, 2, "C2f", [512, True]],
            [-1, 1, "Conv", [1024, 3, 2]],
            [-1, 2, "C2f", [1024, True]],
            [-1, 1, "SPPF", [1024, 5]]
        ],
        "head": [
            [-1, 1, "nn.Upsample", [None, 2, "nearest"]],
            [[-1, 6], 1, "Concat", [1]],
            [-1, 1, "C2f", [512, False]],
            [-1, 1, "nn.Upsample", [None, 2, "nearest"]],
            [[-1, 4], 1, "Concat", [1]],
            [-1, 1, "C2f", [256, False]],
            [-1, 1, "Conv", [256, 3, 2]],
            [[-1, 12], 1, "Concat", [1]],
            [-1, 1, "C2f", [512, False]],
            [-1, 1, "Conv", [512, 3, 2]],
            [[-1, 9], 1, "Concat", [1]],
            [-1, 1, "C2f", [1024, False]],
            [[15, 18, 21], 1, "Detect", [80]]
        ]
    }
}

# YOLOv8s 配置 (Small - 平衡)
yolov8s_config = {
    "model_name": "yolov8s",
    "description": "YOLOv8 Small - 平衡性能和速度",
    "parameters": {
        "depth_multiple": 0.33,
        "width_multiple": 0.50,
        "max_channels": 1024,
        "backbone": [
            [-1, 1, "Conv", [64, 3, 2]],
            [-1, 1, "Conv", [128, 3, 2]],
            [-1, 2, "C2f", [128, True]],
            [-1, 1, "Conv", [256, 3, 2]],
            [-1, 2, "C2f", [256, True]],
            [-1, 1, "Conv", [512, 3, 2]],
            [-1, 2, "C2f", [512, True]],
            [-1, 1, "Conv", [1024, 3, 2]],
            [-1, 2, "C2f", [1024, True]],
            [-1, 1, "SPPF", [1024, 5]]
        ],
        "head": [
            [-1, 1, "nn.Upsample", [None, 2, "nearest"]],
            [[-1, 6], 1, "Concat", [1]],
            [-1, 1, "C2f", [512, False]],
            [-1, 1, "nn.Upsample", [None, 2, "nearest"]],
            [[-1, 4], 1, "Concat", [1]],
            [-1, 1, "C2f", [256, False]],
            [-1, 1, "Conv", [256, 3, 2]],
            [[-1, 12], 1, "Concat", [1]],
            [-1, 1, "C2f", [512, False]],
            [-1, 1, "Conv", [512, 3, 2]],
            [[-1, 9], 1, "Concat", [1]],
            [-1, 1, "C2f", [1024, False]],
            [[15, 18, 21], 1, "Detect", [80]]
        ]
    }
}

# YOLOv8m 配置 (Medium - 更高精度)
yolov8m_config = {
    "model_name": "yolov8m",
    "description": "YOLOv8 Medium - 更高精度",
    "parameters": {
        "depth_multiple": 0.67,
        "width_multiple": 0.75,
        "max_channels": 1024,
        "backbone": [
            [-1, 1, "Conv", [64, 3, 2]],
            [-1, 1, "Conv", [128, 3, 2]],
            [-1, 2, "C2f", [128, True]],
            [-1, 1, "Conv", [256, 3, 2]],
            [-1, 2, "C2f", [256, True]],
            [-1, 1, "Conv", [512, 3, 2]],
            [-1, 2, "C2f", [512, True]],
            [-1, 1, "Conv", [1024, 3, 2]],
            [-1, 2, "C2f", [1024, True]],
            [-1, 1, "SPPF", [1024, 5]]
        ],
        "head": [
            [-1, 1, "nn.Upsample", [None, 2, "nearest"]],
            [[-1, 6], 1, "Concat", [1]],
            [-1, 1, "C2f", [512, False]],
            [-1, 1, "nn.Upsample", [None, 2, "nearest"]],
            [[-1, 4], 1, "Concat", [1]],
            [-1, 1, "C2f", [256, False]],
            [-1, 1, "Conv", [256, 3, 2]],
            [[-1, 12], 1, "Concat", [1]],
            [-1, 1, "C2f", [512, False]],
            [-1, 1, "Conv", [512, 3, 2]],
            [[-1, 9], 1, "Concat", [1]],
            [-1, 1, "C2f", [1024, False]],
            [[15, 18, 21], 1, "Detect", [80]]
        ]
    }
}

# 所有配置
all_configs = {
    "yolov8n": yolov8n_config,
    "yolov8s": yolov8s_config,
    "yolov8m": yolov8m_config
}

def get_model_config(model_name):
    """获取模型配置"""
    return all_configs.get(model_name, None)

def list_available_configs():
    """列出所有可用的配置"""
    return list(all_configs.keys())
