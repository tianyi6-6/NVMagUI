# NVMagUI 目录结构规范

## 1. 项目根目录结构

```
NVMagUI/
├── .idea/              # IDE 配置文件
├── .trae/              # Trae 相关文件
├── .venv/              # 虚拟环境
├── __pycache__/        # Python 编译缓存
├── config/             # 配置文件目录
├── interface/          # 设备接口目录
├── log/                # 日志文件目录
├── utils/              # 工具函数目录
├── Exp_UI.py           # 主界面文件
├── General.py          # 通用功能文件
├── manager.py          # 状态管理文件
├── *.py                # 其他功能模块文件
├── README.md           # 项目说明文件
├── requirements.txt    # 依赖文件
└── CODE_STYLE.md       # 代码风格规范
```

## 2. 目录说明

### 2.1 config/ 目录
- 存放配置文件
- 按设备类型和功能分类
- 例如：exp_config.ini, system_config.ini 等

### 2.2 interface/ 目录
- 存放设备接口代码
- 按设备类型分类子目录
- 例如：Lockin/, Thermometer/ 等

### 2.3 log/ 目录
- 存放日志文件
- 按日期或功能分类
- 例如：experiment_log.txt 等

### 2.4 utils/ 目录
- 存放工具函数
- 按功能分类子目录
- 例如：signal_process/ 等

## 3. 文件组织规范

### 3.1 模块文件
- 功能模块文件应放在项目根目录
- 文件名应清晰表达其功能
- 例如：dc_panel.py, cw_panel.py 等

### 3.2 配置文件
- 配置文件应放在 config/ 目录
- 文件名应包含设备类型或功能
- 例如：exp_config_dev1.ini, system_config_dev1.ini 等

### 3.3 接口文件
- 设备接口文件应放在 interface/ 相应子目录
- 文件名应清晰表达设备类型
- 例如：LIA_Mini_DoubleMW.py, Thermometer_4ch.py 等

### 3.4 工具函数文件
- 工具函数文件应放在 utils/ 相应子目录
- 文件名应清晰表达其功能
- 例如：signal_process.py 等

## 4. 新文件和模块的存放位置

### 4.1 新功能模块
- 功能模块文件应放在项目根目录
- 文件名应遵循 snake_case 命名约定
- 例如：new_feature_panel.py

### 4.2 新设备接口
- 新设备接口文件应放在 interface/ 相应子目录
- 如无对应子目录，应创建新的子目录
- 文件名应清晰表达设备类型

### 4.3 新工具函数
- 新工具函数文件应放在 utils/ 相应子目录
- 如无对应子目录，应创建新的子目录
- 文件名应清晰表达其功能

### 4.4 新配置文件
- 新配置文件应放在 config/ 目录
- 文件名应包含设备类型或功能
- 例如：new_device_config.ini

## 5. 目录结构维护

### 5.1 定期清理
- 定期清理 __pycache__/ 目录
- 定期清理 log/ 目录中的旧日志文件

### 5.2 版本控制
- 配置文件应纳入版本控制
- 日志文件不应纳入版本控制
- 虚拟环境不应纳入版本控制

## 6. 示例

### 6.1 添加新设备接口
```
interface/
└── NewDevice/
    ├── NewDevice_Backend.py
    └── NewDevice_Config.py
```

### 6.2 添加新功能模块
```
NVMagUI/
└── new_feature_panel.py
```

### 6.3 添加新工具函数
```
utils/
└── new_tool/
    └── new_tool_functions.py
```