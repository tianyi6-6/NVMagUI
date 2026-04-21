# NVMagUI 节点编辑器

## 简介

NVMagUI 节点编辑器是一个基于 PySide6 和 qtpynodeeditor 开发的节点式可视化编程界面，用于控制金刚石磁探测器。它提供了一个直观、灵活的方式来配置和运行实验，支持多种功能模块的可视化配置。

## 功能特点

- **节点式可视化界面**：通过拖拽节点和连线来构建实验流程
- **完整的功能模块**：包括设备管理、示波器模式、锁相放大器模式、CW谱数据采集、PID控制等
- **实时数据可视化**：支持实时数据显示和频谱分析
- **设备接口集成**：集成了锁相放大器、温度计和超声电机等设备接口
- **工作区管理**：支持创建、保存和加载工作区
- **主题支持**：提供深色和浅色主题
- **用户友好**：优化的界面布局和交互，支持键盘快捷键

## 安装

### 依赖项

- Python 3.7+
- PySide6
- qtpynodeeditor
- pyqtgraph

### 安装步骤

1. 克隆代码库：

```bash
git clone https://github.com/yourusername/NVMagUI.git
cd NVMagUI
```

2. 安装依赖项：

```bash
pip install -r requirements.txt
```

3. 运行应用程序：

```bash
python node_editor_app.py
```

## 使用指南

### 基本操作

1. **创建节点**：从节点库中拖拽节点到工作区
2. **连接节点**：点击源节点的输出端口，然后点击目标节点的输入端口
3. **配置节点**：双击节点打开配置对话框
4. **保存工作区**：点击工具栏上的 "Save Workspace" 按钮
5. **加载工作区**：点击工具栏上的 "Load Workspace" 按钮

### 节点类型

#### 配置节点
- **Config Node**：提供设备配置参数

#### 设备管理节点
- **Device Manager**：管理设备连接和状态

#### 示波器节点
- **Oscilloscope AC**：AC 模式示波器
- **Oscilloscope DC**：DC 模式示波器

#### 锁相放大器节点
- **LIA IIR DC**：锁相放大器 IIR DC 模式

#### 频谱节点
- **CW Spectrum**：CW 谱数据采集
- **DC CW Spectrum**：DC CW 谱数据采集
- **All Optical CW Spectrum**：全光谱数据采集

#### 控制节点
- **PID Control**：PID 控制模式

#### 激光节点
- **Laser Phase Optimization**：激光解调相消相位优化

#### 可视化节点
- **Data Visualization**：实时数据可视化
- **Spectrum Visualization**：频谱数据可视化

### 设备连接

1. **锁相放大器**：通过网络或 USB 连接
2. **温度计**：通过 USB 连接
3. **超声电机**：通过串口连接

## 工作流程示例

1. 创建 Config Node 并配置设备参数
2. 创建 Device Manager 节点并连接到 Config Node
3. 创建 Oscilloscope AC 节点并连接到 Device Manager
4. 创建 Data Visualization 节点并连接到 Oscilloscope AC
5. 运行实验并观察数据可视化

## 故障排除

### 设备连接问题
- 检查设备是否正确连接
- 检查网络或串口设置
- 检查设备驱动是否安装

### 节点连接问题
- 确保节点之间的数据类型匹配
- 检查节点是否正确配置

### 性能问题
- 减少节点数量
- 优化数据处理逻辑
- 增加系统内存

## 开发指南

### 项目结构

```
NVMagUI/
├── node_system/            # 节点系统模块
│   ├── node_data.py        # 节点数据结构
│   ├── node_registry.py    # 节点注册表
│   ├── device_interface.py # 设备接口集成
│   ├── workspace_manager.py # 工作区管理
│   ├── visualization_node.py # 数据可视化节点
│   └── theme_manager.py    # 主题管理
├── node_editor_app.py      # 主应用程序
├── test_node_system.py     # 节点系统测试
├── README.md              # 项目文档
└── requirements.txt       # 依赖项
```

### 扩展节点

要创建新节点，需要：

1. 在 `node_data.py` 中定义新的节点类
2. 在 `node_registry.py` 中注册节点
3. 实现节点的输入/输出端口和数据处理逻辑

### 测试

运行测试：

```bash
python test_node_system.py
```

## 许可证

MIT License

## 联系我们

如有问题或建议，请联系：

- 邮箱：your.email@example.com
- GitHub：https://github.com/yourusername/NVMagUI
