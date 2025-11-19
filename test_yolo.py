# YOLO 模型测试脚本
import argparse
import cv2
import os
from ultralytics import YOLO

# 解析命令行参数
parser = argparse.ArgumentParser(description='测试 YOLO 模型')
parser.add_argument('--model', type=str, default='runs/train/exp4/weights/best.pt', help='模型文件路径')
parser.add_argument('--source', type=str, default='dataset/images/val', help='测试图像或目录路径')
parser.add_argument('--conf', type=float, default=0.25, help='置信度阈值')
parser.add_argument('--save', action='store_true', default=True, help='保存预测结果')
parser.add_argument('--show', action='store_true', default=False, help='显示预测结果')
args = parser.parse_args()

# 加载模型
print(f"加载模型: {args.model}")
model = YOLO(args.model)

# 进行预测
print(f"开始预测: {args.source}")
results = model.predict(
    source=args.source,
    conf=args.conf,
    save=args.save,
    show=args.show,
    save_txt=True,
    save_conf=True,
    line_width=2,
    hide_labels=False,
    hide_conf=False
)

# 输出预测结果信息
print("\n预测结果总结:")
print(f"模型: {args.model}")
print(f"测试数据源: {args.source}")
print(f"置信度阈值: {args.conf}")
print(f"预测图像数量: {len(results)}")

# 保存结果目录
if args.save:
    save_dir = results[0].save_dir
    print(f"预测结果保存在: {save_dir}")

# 打印每个图像的预测详情
for i, result in enumerate(results):
    print(f"\n图像 {i+1}/{len(results)}:")
    print(f"  文件名: {os.path.basename(result.path)}")
    print(f"  预测类别数: {len(result.boxes)}")
    print(f"  预测类别:")
    
    for box in result.boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])
        label = model.names[cls]
        print(f"    - {label}: 置信度 {conf:.2f}")

print("\n测试完成！")