# 图像标注完整指南

本文档提供了详细的图像标注工具使用指南，包括安装方式、功能列表、入门教程和最佳实践，帮助您高效、准确地完成图像标注工作。

## 一、标注工具安装方式详细说明

### 1. LabelImg 安装

LabelImg 是一款开源、跨平台的图像标注工具，支持 YOLO、Pascal VOC、COCO 等多种格式。

#### macOS 安装

**方法一：使用 PyPI 安装（推荐）**
```bash
# 安装 LabelImg
pip3 install labelImg

# 直接运行
labelImg
```

**方法二：从源码构建**
```bash
# 克隆仓库
git clone https://github.com/HumanSignal/labelImg.git
cd labelImg

# 安装依赖
pip3 install -r requirements/requirements-macos.txt

# 编译资源文件（重要！必须执行）
make qt5py3

# 运行
python3 labelImg.py
# 或带参数运行
python3 labelImg.py [图片目录] [预定义类别文件]
```

#### Ubuntu Linux 安装

**Python 3 + Qt5**
```bash
sudo apt-get install pyqt5-dev-tools
sudo pip3 install -r requirements/requirements-linux-python3.txt
make qt5py3
python3 labelImg.py
```

#### Windows 安装

**方法一：直接运行**
1. 从 [GitHub Releases](https://github.com/HumanSignal/labelImg/releases) 下载最新的 Windows 可执行文件
2. 解压后直接运行 `labelImg.exe`

**方法二：从源码构建**
```bash
# 安装依赖
pip install pyqt5 lxml

# 克隆仓库
git clone https://github.com/HumanSignal/labelImg.git
cd labelImg

# 编译资源文件
pyrcc5 -o libs/resources.py resources.qrc

# 运行
python labelImg.py
```

### 2. Yolo_mark 安装

Yolo_mark 是专为 YOLO 设计的标注工具：

```bash
git clone https://github.com/AlexeyAB/Yolo_mark.git
cd Yolo_mark

# 编译
cmake .
make

# 运行
./linux_mark.sh
```

### 3. SpeedDP 安装

SpeedDP 是一款 AI 辅助标注工具，提供免费试用版本：

1. 访问 [SpeedDP 官网](https://www.speeddp.com/)
2. 下载适合您系统的安装包
3. 按照安装向导完成安装

## 二、标准工具功能列表

### LabelImg 功能

| 功能类别 | 具体功能 | 描述 |
|---------|---------|------|
| **基本功能** | 图像打开 | 支持单张或批量打开图片 |
| | 标注框创建 | 创建矩形标注框，支持精确调整大小和位置 |
| | 类别标注 | 为标注框添加类别标签，支持预定义类别 |
| | 标注保存 | 保存标注结果到指定目录 |
| **格式支持** | YOLO 格式 | 生成 YOLO 格式的 .txt 标注文件 |
| | Pascal VOC 格式 | 生成 XML 格式的标注文件 |
| | CreateML 格式 | 生成 Apple CreateML 支持的格式 |
| **效率提升** | 快捷键操作 | 丰富的快捷键支持，提高标注效率 |
| | 标注框复制 | 快速复制现有标注框 |
| | 批量处理 | 支持批量打开和处理多张图片 |
| | 标注可视化 | 支持加载和显示已有标注 |
| **界面功能** | 缩放控制 | 支持图片缩放和平移 |
| | 标签显示控制 | 可切换显示/隐藏标注标签 |
| | 验证标记 | 支持标记已验证的图片 |
| **配置选项** | 预定义类别 | 支持加载预定义类别列表 |
| | 自动保存 | 可配置自动保存功能 |
| | 默认保存格式 | 可设置默认的标注保存格式 |

### Yolo_mark 功能

| 功能 | 描述 |
|------|------|
| YOLO 专用 | 专为 YOLO 模型设计，直接生成 YOLO 格式 |
| 键盘操作 | 完全支持键盘操作，标注效率高 |
| 批量处理 | 支持批量处理图片 |
| 标注框调整 | 精确调整标注框位置和大小 |
| 类别管理 | 支持自定义类别列表 |

### SpeedDP 功能

| 功能 | 描述 |
|------|------|
| AI 辅助标注 | 基于深度学习的自动标注建议 |
| 批量处理 | 支持大规模数据集的快速标注 |
| 多人协作 | 支持团队协作标注 |
| 质量控制 | 内置标注质量检查功能 |
| 格式转换 | 支持多种标注格式的转换 |

## 三、标准工具标注入门

### LabelImg 标注入门

#### 1. 启动工具

```bash
# 方式一：直接启动
labelImg

# 方式二：带参数启动
labelImg [图片目录] [预定义类别文件]
```

#### 2. 基本配置

1. **选择图片目录**：点击 "Open Dir" 按钮选择要标注的图片文件夹
2. **设置保存目录**：点击 "Change Save Dir" 设置标注文件保存路径（建议与图片文件夹同级的 `labels` 目录）
3. **加载预定义类别**：点击 "Open Class" 加载预定义的类别列表（可选）
4. **选择标注格式**：点击工具栏中的格式按钮（PascalVOC/YOLO/CreateML）选择保存格式

#### 3. 标注操作

1. **创建标注框**：点击 "Create RectBox" 按钮或按快捷键 `W`
2. **调整标注框**：
   - 鼠标拖动：移动标注框位置
   - 拖动边角：调整标注框大小
   - 键盘箭头键：精确调整位置
3. **添加类别**：创建标注框后，在弹出的对话框中输入类别名称，点击 "OK"
4. **保存标注**：点击 "Save" 按钮或按快捷键 `Ctrl + S`
5. **下一张图片**：按快捷键 `D` 保存当前标注并切换到下一张图片
6. **上一张图片**：按快捷键 `A` 切换到上一张图片

#### 4. YOLO 格式标注特别说明

1. 在工具栏中确保选择了 "YOLO" 格式
2. 首次保存时会自动生成 `classes.txt` 文件，定义类别列表
3. 标注文件格式：`<类别ID> <x_center> <y_center> <width> <height>`
   - 所有坐标都是归一化的（范围：0-1）
   - 类别ID从0开始

### Yolo_mark 标注入门

1. **准备工作**：
   - 确保已编译 Yolo_mark
   - 在 `data` 目录中创建 `obj.names` 文件，定义类别
   - 创建 `train.txt` 文件，包含要标注的图片路径

2. **启动工具**：
   ```bash
   ./linux_mark.sh
   ```

3. **标注操作**：
   - 按 `Enter` 键创建标注框
   - 鼠标拖动调整标注框
   - 按数字键选择类别
   - 按 `Space` 键保存标注
   - 按 `D` 键切换到下一张图片

## 四、标注的最佳实践

### 1. 数据准备阶段

- **建立清晰的目录结构**：
  ```
dataset/
├── images/
│   ├── train/
│   └── val/
└── labels/
    ├── train/
    └── val/
  ```

- **定义明确的类别列表**：
  - 类别名称应简洁明了
  - 避免相似或歧义的类别名称
  - 确保所有标注人员使用统一的类别列表

- **图像预处理**：
  - 确保图片质量清晰，分辨率一致
  - 避免过大或过小的图片（建议 800×600 到 1920×1080 之间）
  - 统一图片格式（推荐使用 .jpg）

### 2. 标注过程

- **标注框规范**：
  - 标注框应紧密包围目标物体
  - 确保目标完全在标注框内，避免裁剪
  - 对于部分遮挡的目标，标注可见部分
  - 避免标注框过大或过小

- **类别标注**：
  - 严格按照预定义类别标注
  - 避免模棱两可的标注，对于不确定的目标，可标注为 "difficult"（如果支持）
  - 确保同一目标在不同图片中的类别一致

- **标注一致性**：
  - 多人标注时，确保标注标准一致
  - 定期进行标注质量检查
  - 对于有争议的标注，组织标注人员讨论确定标准

- **效率提升技巧**：
  - 充分利用快捷键提高标注速度
  - 对于相似目标，使用复制功能快速创建标注框
  - 合理使用批量处理功能

### 3. 质量控制

- **标注验证**：
  - 标注完成后，随机抽查 10-20% 的标注结果
  - 使用工具的标注可视化功能检查标注准确性
  - 检查是否有漏标或误标的情况

- **标注统计**：
  - 统计各类别标注数量，确保类别分布合理
  - 统计每张图片的标注数量，避免标注过少或过多

- **常见问题检查**：
  - 标注框是否与目标完全匹配
  - 类别标注是否正确
  - 标注文件是否与图片文件对应
  - 坐标是否在合理范围内（归一化后应在 0-1 之间）

### 4. 与 YOLO 模型结合使用

- **格式转换**：
  - 确保标注格式与模型要求一致
  - 如需转换格式，使用专门的转换工具

- **数据集配置**：
  - 更新 `dataset.yaml` 文件，确保类别列表与标注一致
  - 配置训练集和验证集的路径

- **训练前检查**：
  - 确保所有图片都有对应的标注文件
  - 检查标注文件格式是否正确
  - 测试模型是否能正确加载数据集

## 五、快捷键列表

### LabelImg 快捷键

| 快捷键 | 功能 |
|--------|------|
| Ctrl + u | 加载目录中的所有图片 |
| Ctrl + r | 更改默认保存目录 |
| Ctrl + s | 保存标注 |
| Ctrl + d | 复制当前标注框 |
| Ctrl + Shift + d | 删除当前图片 |
| Space | 标记当前图片为已验证 |
| W | 创建标注框 |
| D | 下一张图片 |
| A | 上一张图片 |
| Delete | 删除选中的标注框 |
| Ctrl + + | 放大图片 |
| Ctrl + - | 缩小图片 |
| ↑ → ↓ ← | 移动选中的标注框 |

### Yolo_mark 快捷键

| 快捷键 | 功能 |
|--------|------|
| Enter | 创建标注框 |
| Space | 保存标注 |
| D | 下一张图片 |
| A | 上一张图片 |
| C | 删除当前标注框 |
| Q | 退出程序 |
| 数字键 | 选择类别 |

## 六、常见问题解决

### 1. LabelImg 启动错误

**问题**：`ModuleNotFoundError: No module named 'libs.resources'`

**解决方案**：
```bash
# 编译资源文件
make qt5py3
# 或直接运行
pyrcc5 -o libs/resources.py resources.qrc
```

**问题**：Qt 相关错误

**解决方案**：
```bash
# 重新安装 PyQt5
pip3 install --upgrade pyqt5 lxml
```

### 2. 标注格式问题

**问题**：YOLO 格式标注文件中的坐标超出范围

**解决方案**：
- 确保标注框完全在图片范围内
- 使用标注工具的可视化功能检查标注
- 重新标注有问题的图片

### 3. 效率问题

**问题**：标注速度慢

**解决方案**：
- 熟悉并使用快捷键
- 合理设置预定义类别
- 对于相似目标使用复制功能
- 考虑使用 AI 辅助标注工具

## 七、标注工具选择建议

| 工具类型 | 推荐场景 | 优势 |
|---------|---------|------|
| LabelImg | 小规模数据集、多格式需求 | 开源免费、跨平台、操作简单 |
| Yolo_mark | 纯 YOLO 项目、追求效率 | YOLO 专用、键盘操作高效 |
| SpeedDP | 大规模数据集、需要效率提升 | AI 辅助、批量处理、多人协作 |

## 八、扩展阅读

- [LabelImg 官方文档](https://github.com/HumanSignal/labelImg)
- [YOLO 标注格式详细说明](https://github.com/ultralytics/yolov5/wiki/Train-Custom-Data)
- [如何提高目标检测标注质量](https://blog.csdn.net/qq_36556893/article/details/105601162)
- [数据标注质量评估方法](https://towardsdatascience.com/quality-assessment-for-data-annotation-9b8b4588423a)