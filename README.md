# YOLO 自定义图片识别模型训练指南

本项目使用 Ultralytics YOLO 框架训练自定义图片识别模型，支持目标检测、图像分割、姿态估计等任务。

## 项目功能

- ✅ **合成数据生成**：自动生成包含圆形、正方形和三角形的训练数据
- ✅ **模型训练**：支持YOLO11系列模型训练，自定义参数配置
- ✅ **模型测试**：提供测试脚本，可视化预测结果
- ✅ **自动化工作流**：通过Makefile实现一站式操作
- ✅ **跨平台支持**：解决macOS环境下的依赖问题

## 项目结构

```
├── Makefile                  # 自动化任务管理
├── README.md                 # 项目说明文档
├── dataset.yaml              # 数据集配置文件
├── dataset/                  # 生成的训练数据
│   ├── images/               # 训练和验证图像
│   └── labels/               # YOLO格式标注文件
├── dataset_example.yaml      # 数据集配置示例
├── generate_synthetic_data.py # 合成数据生成脚本
├── runs/                     # 训练结果目录
│   └── train/                # 训练实验结果
├── test_yolo.py              # 模型测试脚本
├── train_yolo.py             # 模型训练脚本
└── yolo11n.pt                # YOLO11n预训练模型
```

## 环境安装

### 基础环境要求
- Python >= 3.8
- PyTorch >= 1.8

### 安装 Ultralytics YOLO

```bash
# 使用 pip 安装
pip install ultralytics

# 或者从源码安装（获取最新版本）
git clone https://github.com/ultralytics/ultralytics.git
cd ultralytics
pip install -e .
```

### 验证安装

```bash
python -c "from ultralytics import YOLO; print(YOLO('yolo11n.pt').model.names)"
```

## 数据集准备

### 自动生成合成数据

本项目提供了合成数据生成功能，可以自动创建训练所需的图像和标签：

```bash
# 运行合成数据生成脚本
python generate_synthetic_data.py

# 或者使用Makefile命令
make generate-data
```

生成的数据集结构：

```
dataset/
├── images/
│   ├── train/          # 50张训练图像
│   └── val/            # 10张验证图像
└── labels/
    ├── train/          # 训练集标签文件
    └── val/            # 验证集标签文件
```

生成的数据包含三个类别：
- 0: circle（圆形）
- 1: square（正方形）
- 2: triangle（三角形）

### 自定义数据集

如果需要使用自定义数据集，请按照以下结构准备：

```
dataset/
├── images/
│   ├── train/          # 训练集图像
│   └── val/            # 验证集图像
└── labels/
    ├── train/          # 训练集标签
    └── val/            # 验证集标签
```

### 标签格式

YOLO 使用的标签格式为：
```
class_id x_center y_center width height
```

- `class_id`: 类别索引（从0开始）
- `x_center, y_center`: 目标中心点坐标（相对于图像宽高的比例，范围0-1）
- `width, height`: 目标宽高（相对于图像宽高的比例，范围0-1）

### 数据集配置文件

自动生成的数据会创建 `dataset.yaml` 文件：

```yaml
path: ./dataset  # 数据集根目录
train: images/train     # 训练集图像目录
val: images/val         # 验证集图像目录
nc: 3                   # 类别数量
names: ['circle', 'square', 'triangle']  # 类别名称列表
```

## 训练模型

### 一键训练（推荐）

使用Makefile执行完整训练流程（生成数据+训练）：

```bash
make full-train
```

### 基本用法

```bash
# 使用默认参数训练
python train_yolo.py --data dataset.yaml

# 指定模型和训练轮数
python train_yolo.py --data dataset.yaml --model yolo11n.pt --epochs 20

# 使用自定义图像大小和批量大小
python train_yolo.py --data dataset.yaml --imgsz 640 --batch 8 --device cpu

# 恢复中断的训练
python train_yolo.py --data dataset.yaml --resume
```

### 支持的模型

YOLO11 系列模型：
- `yolo11n.pt` - 纳米级模型（最快，精度较低）
- `yolo11s.pt` - 小型模型
- `yolo11m.pt` - 中型模型
- `yolo11l.pt` - 大型模型
- `yolo11x.pt` - 超大型模型（最慢，精度最高）

也可以使用模型配置文件从头开始训练：
```bash
python train_yolo.py --data dataset.yaml --model yolo11n.yaml
```

### 多GPU训练

```bash
# 使用GPU 0和1
python train_yolo.py --data dataset.yaml --device 0,1

# 使用所有可用GPU
python train_yolo.py --data dataset.yaml --device all
```

## 恢复训练

如果训练过程中断，可以从上次的检查点恢复训练：

```bash
# 自动恢复最近的训练
python train_yolo.py --data dataset.yaml --resume

# 指定特定的检查点文件
python train_yolo.py --data dataset.yaml --resume --resume_path runs/train/exp/weights/last.pt
```

## 训练参数说明

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `--data` | str | `dataset.yaml` | 数据集配置文件路径 |
| `--model` | str | `yolo11n.pt` | 模型文件路径（.pt或.yaml） |
| `--epochs` | int | 100 | 训练轮数 |
| `--imgsz` | int | 640 | 训练图像大小 |
| `--batch` | int | 16 | 批量大小 |
| `--lr0` | float | 0.01 | 初始学习率 |
| `--device` | str | 自动 | 训练设备（0,1或cpu） |
| `--resume` | bool | False | 是否恢复训练 |
| `--resume_path` | str | 自动 | 恢复训练的检查点路径 |
| `--project` | str | `runs/train` | 训练结果保存目录 |
| `--name` | str | `exp` | 训练结果子目录名称 |

## 训练结果

训练完成后，结果将保存在 `runs/train/exp` 目录下，主要包括：

- `weights/`: 训练得到的模型权重
  - `best.pt`: 验证集性能最好的模型
  - `last.pt`: 最后一次保存的模型
- `results.csv`: 训练过程的详细指标
- `confusion_matrix.png`: 混淆矩阵
- `PR_curve.png`: 精确率-召回率曲线
- `F1_curve.png`: F1分数曲线

## 模型测试

### 使用测试脚本

```bash
# 测试训练好的模型
python test_yolo.py --model runs/train/exp5/weights/best.pt --source dataset/images/val

# 自定义置信度阈值
python test_yolo.py --model runs/train/exp5/weights/best.pt --source dataset/images/val --conf 0.5

# 显示预测结果
python test_yolo.py --model runs/train/exp5/weights/best.pt --source dataset/images/val --show
```

### 模型评估

```bash
python -c "from ultralytics import YOLO; YOLO('runs/train/exp5/weights/best.pt').val()"
```

### 模型预测

```python
from ultralytics import YOLO
import cv2

# 加载模型
model = YOLO('runs/train/exp5/weights/best.pt')

# 预测单张图像
results = model('dataset/images/val/image_0000.jpg')

# 显示结果
results[0].show()

# 保存结果
results[0].save('result.jpg')

# 预测多张图像
results = model(['image1.jpg', 'image2.jpg'])
```

## 模型导出

```bash
# 导出为 ONNX 格式
python -c "from ultralytics import YOLO; YOLO('runs/train/exp/weights/best.pt').export(format='onnx')"

# 导出为 TensorRT 格式
python -c "from ultralytics import YOLO; YOLO('runs/train/exp/weights/best.pt').export(format='engine')"

# 导出为 CoreML 格式
python -c "from ultralytics import YOLO; YOLO('runs/train/exp/weights/best.pt').export(format='coreml')"
```

支持的导出格式：`onnx`, `engine`, `coreml`, `tflite`, `pb`, `tfjs`, `paddle`, `ncnn`

## 高级功能

### 自定义训练参数

可以通过修改 `train_yolo.py` 中的 `train_args` 字典添加更多训练参数：

```python
train_args = {
    'data': args.data,
    'epochs': args.epochs,
    'imgsz': args.imgsz,
    'batch': args.batch,
    'lr0': args.lr0,
    'momentum': 0.937,       # 动量
    'weight_decay': 0.0005,  # 权重衰减
    'warmup_epochs': 3.0,    # 预热轮数
    'warmup_momentum': 0.8,  # 预热动量
    'warmup_bias_lr': 0.1,   # 预热学习率
    'box': 7.5,              # 边界框损失权重
    'cls': 0.5,              # 分类损失权重
    'dfl': 1.5,              # 分布焦点损失权重
    'project': args.project,
    'name': args.name,
}
```

### 数据增强

YOLO 默认启用了多种数据增强技术，可以通过参数调整：

```python
train_args = {
    # ... 其他参数
    'augment': True,         # 启用数据增强
    'hsv_h': 0.015,          # 色相调整范围
    'hsv_s': 0.7,            # 饱和度调整范围
    'hsv_v': 0.4,            # 亮度调整范围
    'degrees': 0.0,          # 旋转角度范围
    'translate': 0.1,        # 平移范围
    'scale': 0.5,            # 缩放范围
    'shear': 0.0,            # 剪切范围
    'perspective': 0.0,      # 透视变换范围
    'flipud': 0.0,           # 上下翻转概率
    'fliplr': 0.5,           # 左右翻转概率
    'mosaic': 1.0,           # 马赛克增强概率
    'mixup': 0.0,            # MixUp增强概率
}
```

## Makefile 功能

| 命令 | 说明 |
|------|------|
| `make install` | 安装依赖 |
| `make generate-data` | 生成合成训练数据 |
| `make train` | 训练模型 |
| `make full-train` | 生成数据并训练模型 |
| `make val` | 验证模型 |
| `make predict` | 模型预测 |
| `make export` | 导出模型 |
| `make clean` | 清理临时文件 |
| `make help` | 查看帮助信息 |

## 常见问题

### macOS 环境下缺少 _lzma 模块

项目已内置解决方案，自动模拟 lzma 模块功能。

### 训练过程中断如何恢复？

使用 `--resume` 参数恢复训练：

```bash
python train_yolo.py --data dataset.yaml --resume
```

### 如何提高模型精度？

- 增加训练轮数：`--epochs 50`
- 使用更大的模型：`--model yolo11s.pt`
- 增加图像大小：`--imgsz 800`
- 生成更多训练数据：修改 `generate_synthetic_data.py` 中的参数

### 测试时没有检测到目标

- 降低置信度阈值：`--conf 0.1`
- 检查模型路径是否正确
- 确保测试图像与训练数据格式一致

## 九、图片标注指南

如果您需要标注真实图片来扩展数据集，可以参考我们的 [图片标注指南](ANNOTATION_GUIDE.md)，其中介绍了多种常用的 YOLO 模型标注工具和使用方法。

### 使用项目内置的LabelImg启动脚本

本项目提供了便捷的LabelImg启动脚本，自动处理依赖安装和资源编译：

```bash
# 运行LabelImg启动脚本
./start_labelimg.sh
```

该脚本会自动执行以下操作：
1. 检查并安装LabelImg依赖（PyQt5、lxml）
2. 编译LabelImg资源文件（make qt5py3）
3. 启动LabelImg应用程序

**注意：** 首次运行时需要编译资源文件，可能会稍微慢一些。

## 十、参考文档

- [Ultralytics YOLO 官方文档](https://docs.ultralytics.com/)
- [YOLO 训练模式文档](https://docs.ultralytics.com/zh/modes/train/)
- [YOLO 模型导出文档](https://docs.ultralytics.com/zh/modes/export/)

## 十一、许可证

本项目使用 Ultralytics YOLO 的许可证，请参考 [Ultralytics LICENSE](https://github.com/ultralytics/ultralytics/blob/main/LICENSE)。