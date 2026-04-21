# NVMagUI 代码风格规范

## 1. 代码缩进
- 使用 4 个空格进行缩进，不使用制表符
- 确保缩进一致，避免混合使用空格和制表符

## 2. 命名约定
### 2.1 变量和函数
- 使用小写字母和下划线（snake_case）
- 变量名应清晰表达其用途
- 函数名应使用动词开头，清晰表达其功能

### 2.2 类名
- 使用驼峰命名法（CamelCase）
- 类名应清晰表达其职责

### 2.3 常量
- 使用全大写字母和下划线
- 常量名应清晰表达其含义

## 3. 代码组织
- 代码行长度不超过 120 个字符
- 适当使用空行分隔不同的代码块
- 函数和类之间使用两个空行分隔
- 函数内部使用一个空行分隔不同的逻辑块

## 4. 注释和文档字符串
- 对复杂的代码逻辑添加注释
- 为函数和类添加文档字符串
- 文档字符串应描述函数或类的功能、参数和返回值
- 注释应使用中文，与代码保持一致的语言风格

## 5. 导入语句
- 导入语句应放在文件顶部
- 按照标准库、第三方库、本地模块的顺序组织
- 每个导入组之间使用空行分隔
- 避免使用 `from module import *` 语句

## 6. 异常处理
- 使用 try-except 块处理异常
- 异常类型应具体，避免捕获所有异常
- 异常处理应包含必要的错误信息
- 避免在异常处理中使用裸 except 语句

## 7. 代码风格检查
- 参考 PEP 8 规范
- 保持与现有代码风格一致
- 定期进行代码风格检查

## 8. 示例

### 8.1 函数定义
```python
def calculate_temperature(average_value):
    """计算温度值
    
    Args:
        average_value (float): 平均值
    
    Returns:
        float: 温度值
    """
    temperature = average_value * 2.5
    return temperature
```

### 8.2 类定义
```python
class TemperatureSensor:
    """温度传感器类
    
    用于读取和处理温度传感器数据
    """
    
    def __init__(self, port):
        """初始化温度传感器
        
        Args:
            port (str): 传感器端口
        """
        self.port = port
        self.temperature = 0.0
    
    def read_temperature(self):
        """读取温度值
        
        Returns:
            float: 温度值
        """
        # 读取温度的逻辑
        return self.temperature
```

### 8.3 异常处理
```python
try:
    sensor = TemperatureSensor("COM1")
    temperature = sensor.read_temperature()
except ConnectionError as e:
    logging.error(f"传感器连接失败: {e}")
except Exception as e:
    logging.error(f"读取温度时发生错误: {e}")
```