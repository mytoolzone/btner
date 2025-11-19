# YOLO 自定义模型训练 Makefile
# 支持安装、训练、验证、数据集管理等操作

# 默认参数
DATASET ?= dataset.yaml
MODEL ?= yolo11n.pt
EPOCHS ?= 100
IMGSZ ?= 640
BATCH ?= 16
DEVICE ?= 
PROJECT ?= runs/train
NAME ?= exp

# 安装依赖
.PHONY: install
install:
	@echo "Installing Ultralytics YOLO..."
	pip install ultralytics
	@echo "Installation completed!"

# 从源码安装（获取最新版本）
.PHONY: install-dev
install-dev:
	@echo "Installing Ultralytics YOLO from source..."
	git clone https://github.com/ultralytics/ultralytics.git
	cd ultralytics && pip install -e .
	@echo "Development installation completed!"

# 验证安装
.PHONY: check
check:
	@echo "Checking YOLO installation..."
	python -c "from ultralytics import YOLO; print('YOLO version:', YOLO.__version__)"
	@echo "Installation check completed!"

# 训练模型
.PHONY: train
train:
	@echo "Training YOLO model..."
	@if [ ! -f "$(DATASET)" ]; then \
		 echo "Error: Dataset configuration file $(DATASET) not found!"; \
		 echo "Please create it first using 'make dataset-example' as reference."; \
		 exit 1; \
	fi
	python train_yolo.py \
		--data $(DATASET) \
		--model $(MODEL) \
		--epochs $(EPOCHS) \
		--imgsz $(IMGSZ) \
		--batch $(BATCH) \
		--device $(DEVICE) \
		--project $(PROJECT) \
		--name $(NAME)
	@echo "Training completed!"

# 恢复训练
.PHONY: resume
resume:
	@echo "Resuming YOLO training..."
	@if [ ! -f "$(DATASET)" ]; then \
		 echo "Error: Dataset configuration file $(DATASET) not found!"; \
		 exit 1; \
	fi
	python train_yolo.py \
		--data $(DATASET) \
		--model $(MODEL) \
		--epochs $(EPOCHS) \
		--imgsz $(IMGSZ) \
		--batch $(BATCH) \
		--device $(DEVICE) \
		--project $(PROJECT) \
		--name $(NAME) \
		--resume
	@echo "Training resumed!"

# 验证模型
.PHONY: val
val:
	@echo "Validating YOLO model..."
	@if [ -z "$(MODEL_PATH)" ]; then \
		 echo "Error: Please specify model path using MODEL_PATH='path/to/model.pt'"; \
		 exit 1; \
	fi
	@if [ ! -f "$(DATASET)" ]; then \
		 echo "Error: Dataset configuration file $(DATASET) not found!"; \
		 exit 1; \
	fi
	python -c "from ultralytics import YOLO; YOLO('$(MODEL_PATH)').val(data='$(DATASET)', imgsz=$(IMGSZ))"
	@echo "Validation completed!"

# 预测单张图像
.PHONY: predict
predict:
	@echo "Running YOLO prediction..."
	@if [ -z "$(MODEL_PATH)" ]; then \
		 echo "Error: Please specify model path using MODEL_PATH='path/to/model.pt'"; \
		 exit 1; \
	fi
	@if [ -z "$(IMAGE_PATH)" ]; then \
		 echo "Error: Please specify image path using IMAGE_PATH='path/to/image.jpg'"; \
		 exit 1; \
	fi
	python -c "from ultralytics import YOLO; YOLO('$(MODEL_PATH)')('$(IMAGE_PATH)').show()"
	@echo "Prediction completed!"

# 导出模型
.PHONY: export
export:
	@echo "Exporting YOLO model..."
	@if [ -z "$(MODEL_PATH)" ]; then \
		 echo "Error: Please specify model path using MODEL_PATH='path/to/model.pt'"; \
		 exit 1; \
	fi
	@if [ -z "$(FORMAT)" ]; then \
		 echo "Error: Please specify export format using FORMAT='onnx'"; \
		 exit 1; \
	fi
	python -c "from ultralytics import YOLO; YOLO('$(MODEL_PATH)').export(format='$(FORMAT)')"
	@echo "Model exported as $(FORMAT) format!"

# 创建数据集配置文件示例
.PHONY: dataset-example
dataset-example:
	@echo "Creating dataset configuration example..."
	cp dataset_example.yaml $(DATASET)
	@echo "Dataset configuration file $(DATASET) created!"
	@echo "Please edit it with your actual dataset path and classes."

# 创建数据集目录结构
.PHONY: dataset-structure
dataset-structure:
	@echo "Creating dataset directory structure..."
	mkdir -p dataset/images/train
	mkdir -p dataset/images/val
	mkdir -p dataset/labels/train
	mkdir -p dataset/labels/val
	@echo "Dataset directory structure created:"
	@echo "  dataset/"
	@echo "  ├── images/"
	@echo "  │   ├── train/"
	@echo "  │   └── val/"
	@echo "  └── labels/"
	@echo "      ├── train/"
	@echo "      └── val/"

# 清理训练结果
.PHONY: clean
clean:
	@echo "Cleaning training results..."
	rm -rf runs/train/*
	@echo "Cleanup completed!"

# 清理所有生成文件
.PHONY: clean-all
clean-all:
	@echo "Cleaning all generated files..."
	rm -rf runs/ ultralytics/ *.pt *.onnx *.engine
	@echo "Full cleanup completed!"

# 生成合成数据集
.PHONY: generate-data
generate-data:
	@echo "Generating synthetic dataset..."
	python generate_synthetic_data.py
	@echo "Synthetic dataset generated successfully!"

# 完整训练流程（生成数据 + 训练）
.PHONY: full-train
full-train:
	@echo "Starting full training process..."
	@$(MAKE) generate-data
	@$(MAKE) train
	@echo "Full training process completed!"

# 显示帮助信息
.PHONY: help
help:
	@echo "YOLO Custom Model Training Makefile"
	@echo "=================================="
	@echo "Available commands:"
	@echo ""
	@echo "Installation:"
	@echo "  make install           - Install Ultralytics YOLO"
	@echo "  make install-dev       - Install from source (latest version)"
	@echo "  make check             - Verify YOLO installation"
	@echo ""
	@echo "Training:"
	@echo "  make train             - Train YOLO model"
	@echo "  make resume            - Resume interrupted training"
	@echo "  make full-train        - Generate synthetic data and train model"
	@echo "  make train DATASET=my_dataset.yaml MODEL=yolo11m.pt EPOCHS=200 - Customize training parameters"
	@echo ""
	@echo "Evaluation & Prediction:"
	@echo "  make val MODEL_PATH=runs/train/exp/weights/best.pt - Validate model"
	@echo "  make predict MODEL_PATH=runs/train/exp/weights/best.pt IMAGE_PATH=test.jpg - Predict single image"
	@echo "  make export MODEL_PATH=runs/train/exp/weights/best.pt FORMAT=onnx - Export model to ONNX"
	@echo ""
	@echo "Dataset Management:"
	@echo "  make dataset-example   - Create dataset configuration example"
	@echo "  make dataset-structure - Create dataset directory structure"
	@echo "  make generate-data     - Generate synthetic training data"
	@echo ""
	@echo "Cleanup:"
	@echo "  make clean             - Clean training results"
	@echo "  make clean-all         - Clean all generated files"
	@echo ""
	@echo "Help:"
	@echo "  make help              - Show this help message"
	@echo ""
	@echo "Example usage:"
	@echo "  make install"
	@echo "  make generate-data"
	@echo "  make train"
	@echo ""
	@echo "One-click full process:"
	@echo "  make full-train"
	@echo "  make val MODEL_PATH=runs/train/exp/weights/best.pt"
	@echo "  make predict MODEL_PATH=runs/train/exp/weights/best.pt IMAGE_PATH=test.jpg"