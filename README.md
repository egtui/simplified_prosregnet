# Simplified ProsRegNet

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch](https://img.shields.io/badge/PyTorch-1.8+-red.svg)](https://pytorch.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://img.shields.io/badge/tests-passing-green.svg)](./tests/)

简化版ProsRegNet是一个基于深度学习的医学图像配准框架，专门用于前列腺MRI和病理组织图像的配准任务。本项目是对原始ProsRegNet的简化和重构，保持核心配准功能的同时，提供了更清晰的架构、完整的单元测试和Linux环境的完全兼容性。

## 🚀 主要特性

- **核心配准能力**：保留原始ProsRegNet的四层核心架构（特征提取、特征相关性、回归预测、几何变换）
- **简化架构**：去除冗余代码，提供清晰的模块化设计
- **完整测试覆盖**：超过80%的测试覆盖率，确保代码可靠性
- **配置管理**：使用YAML配置文件统一管理所有参数
- **Linux兼容**：完全适配Linux环境，移除Windows特定代码
- **易于使用**：提供简单的训练和推理接口
- **可扩展性**：支持多种骨干网络和几何变换模型

## 📋 系统要求

### 最低要求
- Python 3.7+
- PyTorch 1.8+
- 4GB RAM
- 2GB 可用磁盘空间

### 推荐配置
- Python 3.8+
- PyTorch 1.10+
- 8GB+ RAM
- GPU支持（可选，用于加速训练）
- 10GB+ 可用磁盘空间

### 支持的操作系统
- Ubuntu 18.04+
- CentOS 7+
- macOS 10.15+
- Windows 10+（通过WSL2）

## 🔧 安装指南

### 方式一：使用pip安装（推荐）

```bash
# 克隆项目
git clone https://github.com/simplified-prosregnet/simplified-prosregnet.git
cd simplified-prosregnet

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
# 或 venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 安装项目
pip install -e .
```

### 方式二：开发者安装

```bash
# 克隆项目
git clone https://github.com/simplified-prosregnet/simplified-prosregnet.git
cd simplified-prosregnet

# 创建开发环境
python -m venv dev_env
source dev_env/bin/activate

# 安装开发依赖
pip install -e ".[dev]"

# 运行测试确保安装成功
python scripts/run_tests.py
```

### 方式三：Docker安装（即将支持）

```bash
# 构建Docker镜像
docker build -t simplified-prosregnet .

# 运行容器
docker run -it --rm simplified-prosregnet
```

## 🚀 快速开始

### 1. 准备数据

将您的图像数据按以下结构组织：

```
data/
├── train/
│   ├── source_001.png
│   ├── target_001.png
│   ├── source_002.png
│   ├── target_002.png
│   └── ...
├── val/
│   ├── source_001.png
│   ├── target_001.png
│   └── ...
└── test/
    ├── source_001.png
    ├── target_001.png
    └── ...
```

### 2. 配置模型

编辑配置文件 `config/default.yaml`：

```yaml
# 模型配置
model:
  backbone: "resnet101"          # 或 "vgg16"
  geometric_model: "affine"      # 或 "tps"
  normalize_features: true
  use_cuda: true

# 训练配置
training:
  batch_size: 32
  learning_rate: 0.0003
  num_epochs: 50

# 数据配置
data:
  train_path: "data/train"
  val_path: "data/val"
  image_size: [240, 240]
```

### 3. 训练模型

```bash
# 使用默认配置训练
python scripts/train.py

# 使用自定义配置
python scripts/train.py --config config/my_config.yaml

# 指定输出目录
python scripts/train.py --output-dir ./my_experiment

# 从检查点恢复训练
python scripts/train.py --resume checkpoints/checkpoint_epoch_10.pth
```

### 4. 推理预测

```bash
# 单图像推理
python scripts/inference.py \
    --checkpoint checkpoints/best_model.pth \
    --source data/test/source_001.png \
    --target data/test/target_001.png \
    --output results/

# 生成可视化结果
python scripts/inference.py \
    --checkpoint checkpoints/best_model.pth \
    --source data/test/source_001.png \
    --target data/test/target_001.png \
    --output results/ \
    --visualize \
    --save-intermediate
```

## 📚 详细使用指南

### 训练自定义模型

#### 1. 创建自定义配置

```yaml
# config/my_config.yaml
model:
  backbone: "vgg16"
  geometric_model: "tps"
  normalize_features: true
  normalize_matches: true
  use_cuda: true

training:
  batch_size: 16
  learning_rate: 0.001
  num_epochs: 100
  optimizer: "adam"
  loss_type: "ssd"

data:
  train_path: "my_data/train"
  val_path: "my_data/val"
  image_size: [256, 256]
  augmentation:
    enabled: true
    rotation_range: 15
    scale_range: [0.8, 1.2]
```

#### 2. 使用Python API

```python
from src.models import create_prosregnet
from src.training import create_trainer
from src.utils import ConfigManager

# 加载配置
config_manager = ConfigManager()
config = config_manager.load_config('config/my_config.yaml')

# 创建模型
model = create_prosregnet(config)

# 创建训练器
trainer = create_trainer(model, 'config/my_config.yaml')

# 训练模型
history = trainer.train(train_loader, val_loader)
```

### 高级推理功能

#### 1. 批量推理

```python
from src.models import create_prosregnet
from src.inference import create_predictor

# 创建模型和推理器
model = create_prosregnet(config)
predictor = create_predictor(model, 'config/default.yaml')

# 加载模型
predictor.load_model_checkpoint('checkpoints/best_model.pth')

# 批量推理
results = predictor.predict_batch(source_images, target_images)

# 保存结果
predictor.save_results(results, 'batch_results/')
```

#### 2. 质量评估

```python
# 获取详细的质量指标
result = predictor.predict_single(
    source_image, target_image, 
    return_intermediate=True
)

print(f"MSE: {result['metrics']['mse']:.6f}")
print(f"PSNR: {result['metrics']['psnr']:.2f} dB")
print(f"SSIM: {result['metrics']['ssim']:.4f}")
print(f"NCC: {result['metrics']['ncc']:.4f}")
```

## 🧪 运行测试

本项目包含完整的单元测试套件，确保代码质量和可靠性。

### 运行所有测试

```bash
# 使用测试脚本
python scripts/run_tests.py

# 生成覆盖率报告
python scripts/run_tests.py --coverage

# 详细输出
python scripts/run_tests.py --verbose

# 只运行快速测试
python scripts/run_tests.py --fast
```

### 使用pytest直接运行

```bash
# 运行所有测试
pytest tests/

# 运行特定模块测试
pytest tests/test_models.py

# 生成覆盖率报告
pytest --cov=src --cov-report=html tests/

# 并行运行测试
pytest -n auto tests/
```

### 测试覆盖范围

- ✅ 模型组件单元测试
- ✅ 数据处理和加载测试
- ✅ 训练流程测试
- ✅ 推理流程测试
- ✅ 配置管理测试
- ✅ 工具函数测试
- ✅ 端到端集成测试
- ✅ 性能和兼容性测试

## 📁 项目结构

```
simplified_prosregnet/
├── config/                    # 配置文件
│   ├── default.yaml          # 默认配置
│   └── linux_config.yaml     # Linux特定配置
├── src/                       # 源代码
│   ├── models/               # 核心模型
│   │   ├── feature_extractor.py
│   │   ├── correlation_layer.py
│   │   ├── regression_net.py
│   │   └── prosregnet.py
│   ├── data/                 # 数据处理
│   │   ├── dataset.py
│   │   └── transforms.py
│   ├── training/             # 训练逻辑
│   │   └── trainer.py
│   ├── inference/            # 推理逻辑
│   │   └── predictor.py
│   └── utils/                # 工具函数
│       ├── config_manager.py
│       └── geometric_transform.py
├── tests/                     # 单元测试
│   ├── test_models.py
│   ├── test_data.py
│   ├── test_training.py
│   ├── test_inference.py
│   ├── test_utils.py
│   └── test_integration.py
├── scripts/                   # 脚本文件
│   ├── train.py              # 训练脚本
│   ├── inference.py          # 推理脚本
│   └── run_tests.py          # 测试脚本
├── requirements.txt           # 依赖管理
├── setup.py                  # 安装配置
└── README.md                 # 项目说明
```

## 🔧 配置参数说明

### 模型配置

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `backbone` | str | "resnet101" | 特征提取骨干网络 (resnet101/vgg16) |
| `geometric_model` | str | "affine" | 几何变换模型 (affine/tps) |
| `normalize_features` | bool | true | 是否归一化特征 |
| `normalize_matches` | bool | true | 是否归一化匹配 |
| `use_cuda` | bool | true | 是否使用GPU加速 |

### 训练配置

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `batch_size` | int | 32 | 批次大小 |
| `learning_rate` | float | 0.0003 | 学习率 |
| `num_epochs` | int | 50 | 训练轮数 |
| `optimizer` | str | "adam" | 优化器类型 |
| `loss_type` | str | "ssd" | 损失函数类型 |

### 数据配置

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `image_size` | list | [240, 240] | 输入图像尺寸 |
| `train_path` | str | "data/train" | 训练数据路径 |
| `val_path` | str | "data/val" | 验证数据路径 |
| `augmentation.enabled` | bool | true | 是否启用数据增强 |

## 🐛 故障排除

### 常见问题

#### 1. CUDA内存不足

```bash
# 减少批次大小
# 在配置文件中设置：
training:
  batch_size: 16  # 或更小

# 或使用CPU模式
model:
  use_cuda: false
```

#### 2. 依赖包冲突

```bash
# 重新创建虚拟环境
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 3. 测试失败

```bash
# 检查Python版本
python --version  # 应该 >= 3.7

# 检查PyTorch安装
python -c "import torch; print(torch.__version__)"

# 重新运行测试
python scripts/run_tests.py --verbose
```

#### 4. 训练收敛问题

```yaml
# 调整学习率
training:
  learning_rate: 0.0001  # 降低学习率

# 或使用不同的优化器
training:
  optimizer: "sgd"
```

### 性能优化建议

1. **使用GPU加速**：如果有GPU，确保设置 `use_cuda: true`
2. **调整批次大小**：根据内存情况调整 `batch_size`
3. **数据预处理**：使用适当的 `num_workers` 加速数据加载
4. **混合精度训练**：对于支持的GPU，启用 `mixed_precision: true`

## 📖 API参考

### 核心模型类

#### ProsRegNet

```python
class ProsRegNet(nn.Module):
    def __init__(
        self,
        geometric_model: str = 'affine',
        backbone: str = 'resnet101',
        normalize_features: bool = True,
        use_cuda: bool = True
    ):
        """
        初始化ProsRegNet模型
        
        Args:
            geometric_model: 几何变换模型 ('affine' 或 'tps')
            backbone: 特征提取网络 ('resnet101' 或 'vgg16')
            normalize_features: 是否归一化特征
            use_cuda: 是否使用CUDA
        """
    
    def forward(self, batch: Dict[str, torch.Tensor]) -> torch.Tensor:
        """前向传播"""
    
    def extract_features(self, image: torch.Tensor) -> torch.Tensor:
        """提取图像特征"""
    
    def get_model_info(self) -> Dict[str, Any]:
        """获取模型信息"""
```

#### Trainer

```python
class Trainer:
    def __init__(
        self,
        model: ProsRegNet,
        config: Dict[str, Any],
        device: torch.device = None
    ):
        """初始化训练器"""
    
    def train(
        self,
        train_loader: DataLoader,
        val_loader: Optional[DataLoader] = None
    ) -> Dict[str, list]:
        """执行完整训练流程"""
    
    def save_checkpoint(self, is_best: bool = False):
        """保存模型检查点"""
    
    def load_checkpoint(self, checkpoint_path: str):
        """加载模型检查点"""
```

#### Predictor

```python
class Predictor:
    def __init__(
        self,
        model: ProsRegNet,
        config: Dict[str, Any],
        device: torch.device = None
    ):
        """初始化推理器"""
    
    def predict_single(
        self,
        source_image: torch.Tensor,
        target_image: torch.Tensor,
        return_intermediate: bool = False
    ) -> Dict[str, Any]:
        """单样本推理"""
    
    def predict_batch(
        self,
        source_images: torch.Tensor,
        target_images: torch.Tensor
    ) -> List[Dict[str, Any]]:
        """批量推理"""
    
    def visualize_results(
        self,
        source_image: torch.Tensor,
        target_image: torch.Tensor,
        result: Dict[str, Any],
        save_path: Optional[str] = None
    ) -> plt.Figure:
        """可视化结果"""
```

## 🤝 贡献指南

我们欢迎社区贡献！请遵循以下步骤：

1. **Fork项目**到您的GitHub账户
2. **创建特性分支**：`git checkout -b feature/amazing-feature`
3. **提交更改**：`git commit -m 'Add amazing feature'`
4. **推送分支**：`git push origin feature/amazing-feature`
5. **创建Pull Request**

### 开发规范

- 遵循PEP 8代码风格
- 为新功能编写单元测试
- 更新相关文档
- 确保所有测试通过

### 代码质量检查

```bash
# 代码格式化
black src/ tests/
isort src/ tests/

# 代码检查
flake8 src/ tests/

# 运行测试
python scripts/run_tests.py --coverage
```

## 📄 许可证

本项目采用MIT许可证 - 详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

- 原始ProsRegNet项目：[pimed/ProsRegNet](https://github.com/pimed/ProsRegNet)
- PyTorch团队提供的深度学习框架
- 所有贡献者和社区成员

## 📞 联系我们

- **项目主页**：https://github.com/simplified-prosregnet/simplified-prosregnet
- **问题报告**：https://github.com/simplified-prosregnet/simplified-prosregnet/issues
- **文档**：https://simplified-prosregnet.readthedocs.io/
- **邮箱**：prosregnet@example.com

## 📈 更新日志

### v1.0.0 (2024-01-XX)
- 🎉 初始发布
- ✨ 完整的ProsRegNet简化实现
- 🧪 80%+测试覆盖率
- 📚 完整文档和使用指南
- 🐧 Linux环境完全兼容
- ⚙️ YAML配置管理系统

---

如果您觉得这个项目有用，请给我们一个⭐️！