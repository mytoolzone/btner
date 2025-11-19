#!/bin/bash

# LabelImg 启动脚本

# 检查是否在正确目录
if [ ! -d "labelImg" ]; then
    echo "错误：labelImg目录不存在！"
    echo "正在为您克隆并安装LabelImg..."
    git clone https://github.com/HumanSignal/labelImg.git
fi

# 进入目录
cd labelImg

# 检查依赖
if ! pip3 list | grep -q "pyqt5"; then
    echo "安装PyQt5依赖..."
    pip3 install pyqt5
fi

if ! pip3 list | grep -q "lxml"; then
    echo "安装lxml依赖..."
    pip3 install lxml
fi

# 启动LabelImg
echo "启动LabelImg..."
python3 labelImg.py