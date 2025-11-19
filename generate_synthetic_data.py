#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成合成数据集用于YOLO模型训练
创建简单的彩色形状图像和对应的YOLO格式标注
"""

import os
import cv2
import numpy as np
import random

# 配置参数
NUM_TRAIN_IMAGES = 50
NUM_VAL_IMAGES = 10
IMAGE_SIZE = 640
NUM_SHAPES_PER_IMAGE = [1, 5]  # 每张图像的形状数量范围
CLASSES = ['circle', 'square', 'triangle']
COLORS = {
    'circle': (0, 0, 255),      # 红色
    'square': (0, 255, 0),      # 绿色
    'triangle': (255, 0, 0)     # 蓝色
}

# 创建数据集目录结构
def create_dataset_structure():
    """创建数据集目录结构"""
    directories = [
        'dataset/images/train',
        'dataset/images/val',
        'dataset/labels/train',
        'dataset/labels/val'
    ]
    
    for dir_path in directories:
        os.makedirs(dir_path, exist_ok=True)
    
    print(f"Created dataset directory structure in {os.getcwd()}/dataset/")

# 生成随机形状
def generate_shape(image, shape_type, min_size=20, max_size=150):
    """在图像上生成随机形状并返回标注信息"""
    height, width = image.shape[:2]
    
    # 随机生成形状大小
    size = random.randint(min_size, max_size)
    
    # 随机生成位置（确保形状完全在图像内）
    x = random.randint(size//2, width - size//2)
    y = random.randint(size//2, height - size//2)
    
    # 生成形状
    if shape_type == 'circle':
        cv2.circle(image, (x, y), size//2, COLORS[shape_type], -1)
        cv2.circle(image, (x, y), size//2, (0, 0, 0), 2)
    elif shape_type == 'square':
        top_left = (x - size//2, y - size//2)
        bottom_right = (x + size//2, y + size//2)
        cv2.rectangle(image, top_left, bottom_right, COLORS[shape_type], -1)
        cv2.rectangle(image, top_left, bottom_right, (0, 0, 0), 2)
    elif shape_type == 'triangle':
        points = np.array([
            [x, y - size//2],
            [x - size//2, y + size//2],
            [x + size//2, y + size//2]
        ])
        cv2.drawContours(image, [points], 0, COLORS[shape_type], -1)
        cv2.drawContours(image, [points], 0, (0, 0, 0), 2)
    
    # 转换为YOLO格式的标注
    # YOLO格式: class_id x_center y_center width height (均为相对于图像宽高的比例)
    class_id = CLASSES.index(shape_type)
    x_center = x / width
    y_center = y / height
    shape_width = size / width
    shape_height = size / height
    
    return class_id, x_center, y_center, shape_width, shape_height

# 生成单张图像和对应的标注
def generate_image_and_label(image_id, is_train=True):
    """生成单张图像和对应的YOLO格式标注"""
    # 创建空白图像
    image = np.ones((IMAGE_SIZE, IMAGE_SIZE, 3), dtype=np.uint8) * 255  # 白色背景
    
    # 随机生成形状数量
    num_shapes = random.randint(NUM_SHAPES_PER_IMAGE[0], NUM_SHAPES_PER_IMAGE[1])
    
    # 生成形状和标注
    labels = []
    for _ in range(num_shapes):
        # 随机选择形状类型
        shape_type = random.choice(CLASSES)
        # 生成形状并获取标注
        label = generate_shape(image, shape_type)
        labels.append(label)
    
    # 保存图像
    if is_train:
        image_path = f'dataset/images/train/image_{image_id:04d}.jpg'
        label_path = f'dataset/labels/train/image_{image_id:04d}.txt'
    else:
        image_path = f'dataset/images/val/image_{image_id:04d}.jpg'
        label_path = f'dataset/labels/val/image_{image_id:04d}.txt'
    
    cv2.imwrite(image_path, image)
    
    # 保存标注
    with open(label_path, 'w') as f:
        for label in labels:
            f.write(' '.join(map(str, label)) + '\n')
    
    return image_path, label_path

# 创建数据集配置文件
def create_dataset_config():
    """创建dataset.yaml配置文件"""
    config_content = f"""
path: ./dataset  # 数据集根目录

train: images/train     # 训练集图像目录
val: images/val         # 验证集图像目录

nc: {len(CLASSES)}      # 类别数量
names: {CLASSES}        # 类别名称列表
"""
    
    with open('dataset.yaml', 'w') as f:
        f.write(config_content)
    
    print("Created dataset.yaml configuration file")

# 主函数
def main():
    """主函数"""
    print("="*50)
    print("生成合成数据集")
    print("="*50)
    
    # 创建数据集目录结构
    create_dataset_structure()
    
    # 生成训练集
    print(f"\n生成训练集图像 ({NUM_TRAIN_IMAGES} 张)...")
    for i in range(NUM_TRAIN_IMAGES):
        generate_image_and_label(i, is_train=True)
        if (i+1) % 10 == 0:
            print(f"  已生成 {i+1}/{NUM_TRAIN_IMAGES} 张")
    
    # 生成验证集
    print(f"\n生成验证集图像 ({NUM_VAL_IMAGES} 张)...")
    for i in range(NUM_VAL_IMAGES):
        generate_image_and_label(i, is_train=False)
        if (i+1) % 10 == 0:
            print(f"  已生成 {i+1}/{NUM_VAL_IMAGES} 张")
    
    # 创建数据集配置文件
    create_dataset_config()
    
    print("\n" + "="*50)
    print("合成数据集生成完成！")
    print(f"\n数据集详情：")
    print(f"  - 训练集：{NUM_TRAIN_IMAGES} 张图像")
    print(f"  - 验证集：{NUM_VAL_IMAGES} 张图像")
    print(f"  - 类别：{CLASSES}")
    print(f"  - 图像大小：{IMAGE_SIZE}x{IMAGE_SIZE}")
    print(f"\n数据集位置：{os.getcwd()}/dataset/")
    print("\n接下来可以使用以下命令训练模型：")
    print("  make train")
    print("="*50)

if __name__ == "__main__":
    main()