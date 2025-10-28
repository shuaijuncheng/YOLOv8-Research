"""
数据集划分脚本
将数据集按照指定比例划分为训练集、验证集和测试集
"""

import os
import shutil
import random
from pathlib import Path
import argparse

def split_dataset(source_dir, output_dir, train_ratio=0.7, val_ratio=0.15, test_ratio=0.15, seed=42):
    """
    划分数据集为训练集、验证集和测试集
    
    Args:
        source_dir: 源数据目录（包含images和labels子目录）
        output_dir: 输出目录
        train_ratio: 训练集比例
        val_ratio: 验证集比例  
        test_ratio: 测试集比例
        seed: 随机种子
    """
    # 设置随机种子
    random.seed(seed)
    
    # 检查比例是否合理
    if abs(train_ratio + val_ratio + test_ratio - 1.0) > 1e-6:
        raise ValueError("训练集、验证集和测试集的比例之和必须等于1.0")
    
    # 创建输出目录结构
    output_path = Path(output_dir)
    for split in ['train', 'val', 'test']:
        (output_path / 'images' / split).mkdir(parents=True, exist_ok=True)
        (output_path / 'labels' / split).mkdir(parents=True, exist_ok=True)
    
    source_path = Path(source_dir)
    images_dir = source_path / 'images'
    labels_dir = source_path / 'labels'
    
    # 获取所有图片文件
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'}
    image_files = []
    
    for ext in image_extensions:
        image_files.extend(images_dir.glob(f'*{ext}'))
        image_files.extend(images_dir.glob(f'*{ext.upper()}'))
    
    if not image_files:
        print(f"警告: 在 {images_dir} 中未找到图片文件")
        return
    
    # 随机打乱文件列表
    random.shuffle(image_files)
    
    # 计算划分点
    total_files = len(image_files)
    train_end = int(total_files * train_ratio)
    val_end = train_end + int(total_files * val_ratio)
    
    # 划分文件
    train_files = image_files[:train_end]
    val_files = image_files[train_end:val_end]
    test_files = image_files[val_end:]
    
    print(f"数据集划分完成:")
    print(f"  总文件数: {total_files}")
    print(f"  训练集: {len(train_files)} 个文件 ({len(train_files)/total_files*100:.1f}%)")
    print(f"  验证集: {len(val_files)} 个文件 ({len(val_files)/total_files*100:.1f}%)")
    print(f"  测试集: {len(test_files)} 个文件 ({len(test_files)/total_files*100:.1f}%)")
    
    # 复制文件到对应目录
    def copy_files(files, split_name):
        for img_file in files:
            # 复制图片文件
            dst_img = output_path / 'images' / split_name / img_file.name
            shutil.copy2(img_file, dst_img)
            
            # 复制对应的标签文件
            label_file = labels_dir / (img_file.stem + '.txt')
            if label_file.exists():
                dst_label = output_path / 'labels' / split_name / label_file.name
                shutil.copy2(label_file, dst_label)
            else:
                print(f"警告: 未找到标签文件 {label_file}")
    
    # 复制各集合的文件
    copy_files(train_files, 'train')
    copy_files(val_files, 'val')
    copy_files(test_files, 'test')
    
    print(f"\n文件已复制到: {output_path}")
    print("✅ 数据集划分完成！")

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='划分数据集为训练集、验证集和测试集')
    parser.add_argument('--source', '-s', default='data/my_dataset', 
                       help='源数据目录路径 (默认: data/my_dataset)')
    parser.add_argument('--output', '-o', default='data/my_dataset_split', 
                       help='输出目录路径 (默认: data/my_dataset_split)')
    parser.add_argument('--train-ratio', type=float, default=0.7, 
                       help='训练集比例 (默认: 0.7)')
    parser.add_argument('--val-ratio', type=float, default=0.15, 
                       help='验证集比例 (默认: 0.15)')
    parser.add_argument('--test-ratio', type=float, default=0.15, 
                       help='测试集比例 (默认: 0.15)')
    parser.add_argument('--seed', type=int, default=42, 
                       help='随机种子 (默认: 42)')
    
    args = parser.parse_args()
    
    # 检查源目录是否存在
    if not os.path.exists(args.source):
        print(f"错误: 源目录不存在: {args.source}")
        return
    
    try:
        split_dataset(
            source_dir=args.source,
            output_dir=args.output,
            train_ratio=args.train_ratio,
            val_ratio=args.val_ratio,
            test_ratio=args.test_ratio,
            seed=args.seed
        )
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    main()
