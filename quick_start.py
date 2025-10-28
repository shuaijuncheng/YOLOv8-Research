"""
FiftyOne 精简版 - 快速入门示例
演示 YOLOv8 + FiftyOne 的基本工作流程
"""

import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 导入FiftyOne（现在在analysis/fiftyone目录下）
sys.path.insert(0, str(project_root / "analysis" / "fiftyone"))

import fiftyone as fo
import fiftyone.zoo as foz
from ultralytics import YOLO
import fiftyone.utils.annotations as foua

def example_1_basic_workflow():
    """示例1: 基础工作流 - 加载数据、推理、评估"""
    print("\n" + "="*60)
    print("示例 1: 基础 YOLOv8 工作流")
    print("="*60)
    
    # 1. 加载小型测试数据集（COCO验证集的一部分）
    print("\n[步骤 1] 加载数据集...")
    dataset = foz.load_zoo_dataset(
        "coco-2017",
        split="validation",
        max_samples=50,  # 只加载50张图片用于快速测试
        classes=["person", "car", "dog", "cat"]  # 只加载这几个类别
    )
    print(f"✅ 已加载 {len(dataset)} 个样本")
    
    # 2. 加载YOLOv8模型并推理
    print("\n[步骤 2] 加载 YOLOv8n 模型并推理...")
    model = YOLO("yolov8n.pt")
    dataset.apply_model(model, label_field="yolov8_predictions")
    print("✅ 推理完成")
    
    # 3. 评估模型性能
    print("\n[步骤 3] 评估检测性能...")
    results = dataset.evaluate_detections(
        "yolov8_predictions",
        gt_field="ground_truth",
        eval_key="eval",
        compute_mAP=True
    )
    
    print(f"\n📊 评估结果:")
    print(f"  mAP: {results.mAP():.4f}")
    results.print_report()
    
    # 4. 可视化混淆矩阵
    print("\n[步骤 4] 生成混淆矩阵...")
    plot = results.plot_confusion_matrix(backend="plotly")
    plot.show()
    
    # 清理
    dataset.delete()
    print("\n✅ 示例 1 完成！")

def example_2_draw_annotations():
    """示例2: 绘制标注图像"""
    print("\n" + "="*60)
    print("示例 2: 绘制检测结果到图像")
    print("="*60)
    
    # 加载数据集
    print("\n[步骤 1] 加载数据集...")
    dataset = foz.load_zoo_dataset(
        "coco-2017",
        split="validation",
        max_samples=10
    )
    
    # 推理
    print("\n[步骤 2] YOLOv8 推理...")
    model = YOLO("yolov8n.pt")
    dataset.apply_model(model, label_field="predictions")
    
    # 绘制标注图像
    print("\n[步骤 3] 绘制标注图像到 output/annotated/...")
    import os
    os.makedirs("output/annotated", exist_ok=True)
    
    foua.draw_labeled_images(
        dataset,
        output_dir="output/annotated",
        label_fields=["ground_truth", "predictions"]
    )
    print("✅ 标注图像已保存到 output/annotated/")
    
    # 清理
    dataset.delete()
    print("\n✅ 示例 2 完成！")

def example_3_model_comparison():
    """示例3: 多模型对比"""
    print("\n" + "="*60)
    print("示例 3: 对比不同YOLOv8模型")
    print("="*60)
    
    # 加载数据集
    print("\n[步骤 1] 加载数据集...")
    dataset = foz.load_zoo_dataset(
        "coco-2017",
        split="validation",
        max_samples=30
    )
    
    # 测试不同模型
    models = {
        "yolov8n": "yolov8n.pt",  # Nano - 最小最快
        "yolov8s": "yolov8s.pt",  # Small - 平衡
    }
    
    results_dict = {}
    
    for model_name, model_path in models.items():
        print(f"\n[步骤 2] 测试 {model_name}...")
        model = YOLO(model_path)
        
        # 推理
        dataset.apply_model(model, label_field=model_name)
        
        # 评估
        results = dataset.evaluate_detections(
            model_name,
            gt_field="ground_truth",
            eval_key=f"eval_{model_name}",
            compute_mAP=True
        )
        results_dict[model_name] = results
    
    # 对比结果
    print("\n" + "="*60)
    print("📊 模型对比结果")
    print("="*60)
    for name, res in results_dict.items():
        print(f"{name:15s}: mAP = {res.mAP():.4f}")
    
    # 清理
    dataset.delete()
    print("\n✅ 示例 3 完成！")

def example_4_error_analysis():
    """示例4: 错误分析 - 找出困难样本"""
    print("\n" + "="*60)
    print("示例 4: 错误分析和困难样本识别")
    print("="*60)
    
    # 加载数据集
    print("\n[步骤 1] 加载数据集...")
    dataset = foz.load_zoo_dataset(
        "coco-2017",
        split="validation",
        max_samples=50
    )
    
    # 推理和评估
    print("\n[步骤 2] 推理和评估...")
    model = YOLO("yolov8n.pt")
    dataset.apply_model(model, label_field="predictions")
    
    results = dataset.evaluate_detections(
        "predictions",
        gt_field="ground_truth",
        eval_key="eval",
        compute_mAP=True
    )
    
    # 找出误检最多的样本
    print("\n[步骤 3] 分析误检样本...")
    fp_samples = dataset.sort_by("eval_fp", reverse=True).limit(5)
    
    print("\n误检最多的5个样本:")
    for sample in fp_samples:
        fp_count = sample["eval_fp"]
        fn_count = sample["eval_fn"]
        print(f"  样本 {sample.id[:8]}...: FP={fp_count}, FN={fn_count}")
    
    # 找出漏检最多的样本
    print("\n漏检最多的5个样本:")
    fn_samples = dataset.sort_by("eval_fn", reverse=True).limit(5)
    
    for sample in fn_samples:
        fp_count = sample["eval_fp"]
        fn_count = sample["eval_fn"]
        print(f"  样本 {sample.id[:8]}...: FP={fp_count}, FN={fn_count}")
    
    # 清理
    dataset.delete()
    print("\n✅ 示例 4 完成！")

def main():
    """主函数 - 运行所有示例"""
    print("="*60)
    print("FiftyOne 精简版 - 快速入门")
    print("="*60)
    print("\n本脚本将演示4个常用场景:")
    print("  1. 基础工作流 (加载、推理、评估)")
    print("  2. 绘制标注图像")
    print("  3. 多模型对比")
    print("  4. 错误分析")
    print("\n注意: 将自动下载模型和数据集，首次运行需要时间")
    
    choice = input("\n选择要运行的示例 (1-4, 或 'all' 运行全部): ").strip()
    
    try:
        if choice == '1':
            example_1_basic_workflow()
        elif choice == '2':
            example_2_draw_annotations()
        elif choice == '3':
            example_3_model_comparison()
        elif choice == '4':
            example_4_error_analysis()
        elif choice.lower() == 'all':
            example_1_basic_workflow()
            example_2_draw_annotations()
            example_3_model_comparison()
            example_4_error_analysis()
        else:
            print("无效选择！")
            return
        
        print("\n" + "="*60)
        print("🎉 所有示例运行完成！")
        print("="*60)
        print("\n📚 接下来:")
        print("  - 查看 README_MINIMAL.md 了解更多功能")
        print("  - 开始您自己的实验！")
        
    except Exception as e:
        print(f"\n❌ 运行出错: {e}")
        print("\n💡 可能的原因:")
        print("  - 首次运行需要下载模型和数据集")
        print("  - 需要网络连接")
        print("  - 确保已安装: pip install ultralytics matplotlib plotly")

if __name__ == "__main__":
    main()


