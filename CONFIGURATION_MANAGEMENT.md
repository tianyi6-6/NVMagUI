# NVMagUI 配置管理规范

## 1. 配置文件结构

### 1.1 配置文件格式
- 使用 INI 格式的配置文件
- 使用 configparser 库进行配置文件的读写
- 配置文件应包含必要的注释

### 1.2 配置文件分类
- **系统配置文件**: 存放系统级别的配置，如路径、日志设置等
- **实验配置文件**: 存放实验相关的配置，如设备参数、实验参数等
- **设备配置文件**: 存放特定设备的配置，如通信参数、硬件参数等

## 2. 配置项命名规范

### 2.1 节名命名
- 节名应清晰表达配置的类别
- 节名应使用 PascalCase 命名约定
- 例如：`[Setup]`, `[Path]`, `[Device]`

### 2.2 配置项命名
- 配置项应使用 snake_case 命名约定
- 配置项应清晰表达其用途
- 配置项应使用小写字母和下划线
- 例如：`libusb_path`, `local_data_path`, `ultra_motor_speed`

## 3. 配置文件管理

### 3.1 配置文件存放位置
- 配置文件应存放在 `config/` 目录中
- 按设备类型或功能分类命名
- 例如：`system_config_dev1.ini`, `exp_config_dev1.ini`

### 3.2 配置文件加载
- 使用 `load_config()` 函数加载配置文件
- 配置文件应在程序启动时加载
- 配置文件加载失败时应提供合理的默认值

### 3.3 配置文件修改
- 配置文件的修改应通过程序界面进行
- 配置文件修改后应及时保存
- 配置文件修改应记录日志

## 4. 配置项管理

### 4.1 配置项类型
- 配置项应明确类型，如字符串、整数、浮点数、布尔值等
- 配置项的类型应在注释中说明
- 配置项的类型转换应在程序中处理

### 4.2 配置项默认值
- 每个配置项应提供默认值
- 默认值应合理，确保程序在配置缺失时仍能正常运行
- 默认值应在配置文件中明确标注

### 4.3 配置项范围
- 配置项应明确取值范围
- 配置项的取值范围应在注释中说明
- 程序应验证配置项的取值是否在范围内

## 5. 配置管理示例

### 5.1 配置文件示例
```ini
[Setup]
device_name = 样机1
lockin_port = 192.168.3.100:5005
ultramotor_port = COM12

[Path]
libusb_path = lib/libusb-1.0.dll
local_data_path = data
log_path = log/experiment_log.txt

[Motor]
ultra_motor_speed = 50
ultra_motor_direction = 2

[Device]
editable = True
category = Motor
```

### 5.2 配置加载示例
```python
def load_config(path):
    """加载配置文件
    
    Args:
        path (str): 配置文件路径
    
    Returns:
        configparser.ConfigParser: 配置对象
    """
    config = configparser.ConfigParser()
    config.read(path, encoding='utf-8')
    return config

# 使用示例
sys_config = load_config('config/system_config_dev1.ini')
exp_config = load_config('config/exp_config_dev1.ini')

# 获取配置项
libusb_path = sys_config.get('Path', 'libusb_path', fallback='lib/libusb-1.0.dll')
local_data_path = sys_config.get('Path', 'local_data_path', fallback='data')
```

### 5.3 配置修改示例
```python
def save_config(config, path):
    """保存配置文件
    
    Args:
        config (configparser.ConfigParser): 配置对象
        path (str): 配置文件路径
    """
    with open(path, 'w', encoding='utf-8') as f:
        config.write(f)

# 使用示例
exp_config['Motor']['ultra_motor_speed'] = '60'
save_config(exp_config, 'config/exp_config_dev1.ini')
```

## 6. 配置管理最佳实践

### 6.1 配置项验证
- 在使用配置项前应进行验证
- 验证配置项的类型和取值范围
- 验证失败时应使用默认值并记录警告

### 6.2 配置项文档
- 配置文件应包含详细的注释
- 注释应说明配置项的用途、类型和取值范围
- 配置项的变更应在注释中说明

### 6.3 配置文件版本控制
- 配置文件应纳入版本控制
- 不同设备的配置文件应分别管理
- 配置文件的变更应记录在版本控制中

### 6.4 配置文件备份
- 定期备份配置文件
- 备份文件应包含时间戳
- 备份文件应存放在安全的位置