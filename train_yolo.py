#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用Ultralytics YOLO训练自定义图片识别模型
"""

# 解决 _lzma 模块缺失问题
import sys
import types
import builtins

# 尝试导入 lzma，如果失败则创建一个模拟模块
try:
    import lzma
except ImportError:
    # 创建一个模拟的 lzma 模块
    lzma_module = types.ModuleType('lzma')
    
    # 定义 LZMAError
    class LZMAError(Exception):
        pass
    lzma_module.LZMAError = LZMAError
    
    # 模拟 open 函数，忽略不支持的参数
    def mock_lzma_open(file, mode='rb', *, format=None, check=-1, preset=None, filters=None):
        # 过滤掉内置 open 不支持的参数
        kwargs = {'mode': mode}
        if 'b' not in mode:
            kwargs['encoding'] = 'utf-8'
        return builtins.open(file, **kwargs)
    lzma_module.open = mock_lzma_open
    
    # 简单模拟其他函数
    lzma_module.compress = lambda data, format=None, check=-1, preset=None, filters=None: data
    lzma_module.decompress = lambda data, format=None, memlimit=None: data
    
    # 模拟 LZMAFile 类，实现更多文件操作方法
    class MockLZMAFile:
        def __init__(self, filename, mode='rb', *, format=None, check=-1, preset=None, filters=None, encoding=None, errors=None, newline=None):
            self.file = builtins.open(filename, mode, encoding=encoding, errors=errors, newline=newline)
        
        def read(self, size=-1):
            return self.file.read(size)
        
        def write(self, data):
            return self.file.write(data)
        
        def close(self):
            return self.file.close()
        
        def tell(self):
            return self.file.tell()
        
        def seek(self, offset, whence=0):
            return self.file.seek(offset, whence)
        
        def readline(self, size=-1):
            return self.file.readline(size)
        
        def readlines(self, hint=-1):
            return self.file.readlines(hint)
        
        def writelines(self, lines):
            return self.file.writelines(lines)
        
        def __enter__(self):
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            self.close()
            return False
    
    lzma_module.LZMAFile = MockLZMAFile
    
    # 模拟压缩器和解压缩器类
    class MockLZMACompressor:
        def __init__(self, format=None, check=-1, preset=None, filters=None):
            pass
        
        def compress(self, data):
            return data
        
        def flush(self):
            return b''
    
    lzma_module.LZMACompressor = MockLZMACompressor
    
    class MockLZMADecompressor:
        def __init__(self, format=None, memlimit=None, filters=None):
            pass
        
        def decompress(self, data, max_length=None):
            return data
    
    lzma_module.LZMADecompressor = MockLZMADecompressor
    
    # 将模拟模块添加到 sys.modules
    sys.modules['lzma'] = lzma_module

import argparse
import os
from ultralytics import YOLO

def parse_args():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(description='使用Ultralytics YOLO训练自定义图片识别模型')
    
    # 数据集配置
    parser.add_argument('--data', type=str, default='dataset.yaml', 
                        help='数据集配置文件路径')
    
    # 模型配置
    parser.add_argument('--model', type=str, default='yolo11n.pt', 
                        help='模型文件路径，可以是预训练模型(.pt)或模型配置文件(.yaml)')
    
    # 训练参数
    parser.add_argument('--epochs', type=int, default=100, 
                        help='训练轮数')
    parser.add_argument('--imgsz', type=int, default=640, 
                        help='训练图像大小')
    parser.add_argument('--batch', type=int, default=16, 
                        help='批量大小')
    parser.add_argument('--lr0', type=float, default=0.01, 
                        help='初始学习率')
    parser.add_argument('--device', type=str, default='', 
                        help='训练设备，如0,1或cpu')
    
    # 恢复训练
    parser.add_argument('--resume', action='store_true', 
                        help='是否从上次训练中断处恢复')
    parser.add_argument('--resume_path', type=str, default='', 
                        help='恢复训练的检查点路径')
    
    # 输出配置
    parser.add_argument('--project', type=str, default='runs/train', 
                        help='训练结果保存目录')
    parser.add_argument('--name', type=str, default='exp', 
                        help='训练结果子目录名称')
    
    return parser.parse_args()

def main():
    """主函数"""
    args = parse_args()
    
    print("="*50)
    print("Ultralytics YOLO 自定义模型训练")
    print("="*50)
    
    # 检查数据集配置文件是否存在
    if not os.path.exists(args.data):
        print(f"错误：数据集配置文件 {args.data} 不存在")
        print("请先创建数据集配置文件，格式参考：")
        print("  path: /path/to/dataset  # 数据集根目录")
        print("  train: images/train      # 训练集图像目录")
        print("  val: images/val          # 验证集图像目录")
        print("  nc: 2                    # 类别数量")
        print("  names: ['class1', 'class2']  # 类别名称")
        return
    
    # 加载模型
    print(f"\n加载模型：{args.model}")
    model = YOLO(args.model)
    
    # 准备训练参数
    train_args = {
        'data': args.data,
        'epochs': args.epochs,
        'imgsz': args.imgsz,
        'batch': args.batch,
        'lr0': args.lr0,
        'project': args.project,
        'name': args.name,
    }
    
    # 设置训练设备
    if args.device:
        if ',' in args.device:
            # 多GPU训练
            train_args['device'] = [int(d) for d in args.device.split(',')]
        else:
            train_args['device'] = args.device
    
    # 恢复训练设置
    if args.resume:
        if args.resume_path:
            train_args['resume'] = args.resume_path
        else:
            train_args['resume'] = True
    
    print("\n训练参数：")
    for k, v in train_args.items():
        print(f"  {k}: {v}")
    
    # 开始训练
    print("\n开始训练...")
    try:
        results = model.train(**train_args)
        print("\n训练完成！")
        print(f"训练结果保存在：{os.path.join(args.project, args.name)}")
        
        # 评估模型
        print("\n评估模型性能...")
        metrics = model.val()
        print(f"mAP50-95: {metrics.box.map:.4f}")
        print(f"mAP50: {metrics.box.map50:.4f}")
        print(f"mAP75: {metrics.box.map75:.4f}")
        
    except Exception as e:
        print(f"\n训练过程中发生错误：{e}")
        print("请检查错误信息并重新尝试")

if __name__ == "__main__":
    main()