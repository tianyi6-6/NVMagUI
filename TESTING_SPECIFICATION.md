# NVMagUI 测试规范

## 1. 测试类型

### 1.1 单元测试
- 测试单个函数或类的功能
- 测试函数的输入和输出
- 测试边界情况和异常情况

### 1.2 集成测试
- 测试多个模块的协同工作
- 测试模块间的接口
- 测试系统的整体功能

### 1.3 功能测试
- 测试系统的功能是否符合需求
- 测试用户界面的交互
- 测试设备的操作和控制

### 1.4 性能测试
- 测试系统的性能指标
- 测试数据采集和处理的速度
- 测试系统的响应时间

## 2. 测试框架

### 2.1 测试工具
- 使用 Python 内置的 `unittest` 模块进行测试
- 使用 `pytest` 框架进行测试（可选）
- 使用 `mock` 模块进行模拟测试

### 2.2 测试目录结构
- 测试文件应存放在 `tests/` 目录中
- 按模块分类测试文件
- 测试文件命名应与被测试模块对应

## 3. 测试用例设计

### 3.1 测试用例原则
- 测试用例应覆盖主要功能
- 测试用例应覆盖边界情况
- 测试用例应覆盖异常情况
- 测试用例应具有可重复性

### 3.2 测试用例格式
- 测试用例应包含测试名称、测试步骤、预期结果
- 测试用例应清晰、简洁
- 测试用例应便于执行和维护

### 3.3 测试数据
- 测试数据应具有代表性
- 测试数据应覆盖各种场景
- 测试数据应便于管理和维护

## 4. 测试执行

### 4.1 测试运行
- 定期运行测试用例
- 在代码修改后运行相关测试
- 在构建过程中运行测试

### 4.2 测试结果
- 测试结果应清晰、准确
- 测试失败应提供详细的错误信息
- 测试结果应便于分析和定位问题

### 4.3 测试覆盖率
- 测试覆盖率应达到合理水平
- 重点测试核心功能和关键模块
- 定期分析测试覆盖率，补充缺失的测试

## 5. 测试规范示例

### 5.1 单元测试示例
```python
import unittest
from unittest.mock import Mock, patch
from General import load_config, gettimestr, create_dir

class TestGeneralFunctions(unittest.TestCase):
    """测试通用功能模块"""
    
    def test_load_config(self):
        """测试加载配置文件"""
        config = load_config('config/system_config.ini')
        self.assertIsNotNone(config)
        self.assertTrue(config.has_section('Path'))
    
    def test_gettimestr(self):
        """测试获取时间字符串"""
        time_str = gettimestr()
        self.assertIsInstance(time_str, str)
        self.assertEqual(len(time_str), 19)  # 格式：YYYY-MM-DD HH_MM_SS
    
    def test_create_dir(self):
        """测试创建目录"""
        import os
        test_dir = 'test_dir'
        try:
            create_dir(test_dir)
            self.assertTrue(os.path.exists(test_dir))
        finally:
            if os.path.exists(test_dir):
                os.rmdir(test_dir)

if __name__ == '__main__':
    unittest.main()
```

### 5.2 集成测试示例
```python
import unittest
from unittest.mock import Mock, patch
from Exp_UI import ExperimentApp

class TestExperimentApp(unittest.TestCase):
    """测试实验应用集成"""
    
    def setUp(self):
        """设置测试环境"""
        self.app = ExperimentApp()
    
    def test_app_initialization(self):
        """测试应用初始化"""
        self.assertIsNotNone(self.app)
        self.assertEqual(self.app.device_name, "样机1")
    
    def test_load_config(self):
        """测试加载配置"""
        self.assertIsNotNone(self.app.config)
        self.assertIsNotNone(self.app.sys_config)
    
    def test_create_save_dirs(self):
        """测试创建保存目录"""
        import os
        self.assertTrue(os.path.exists(self.app.save_dir))

if __name__ == '__main__':
    unittest.main()
```

### 5.3 模拟测试示例
```python
import unittest
from unittest.mock import Mock, patch
from interface.usm20 import Ultramotor_Backend

class TestUltramotorBackend(unittest.TestCase):
    """测试超声电机后端"""
    
    def setUp(self):
        """设置测试环境"""
        self.motor = Ultramotor_Backend(port="COM12")
    
    @patch('serial.Serial')
    def test_connect_motor(self, mock_serial):
        """测试连接电机"""
        mock_serial.return_value.is_open = True
        result = self.motor.connect_motor()
        self.assertTrue(result)
    
    @patch('serial.Serial')
    def test_disconnect_motor(self, mock_serial):
        """测试断开电机连接"""
        mock_serial.return_value.is_open = True
        self.motor.connect_motor()
        self.motor.disconnect_motor()
        mock_serial.return_value.close.assert_called_once()

if __name__ == '__main__':
    unittest.main()
```

## 6. 测试最佳实践

### 6.1 测试设计
- 测试应针对具体的功能和场景
- 测试应具有明确的预期结果
- 测试应便于理解和维护

### 6.2 测试执行
- 定期运行测试，确保功能正常
- 在代码修改后运行相关测试，确保没有引入新问题
- 集成测试到持续集成流程中

### 6.3 测试维护
- 及时更新测试用例，适应代码变化
- 移除过时的测试用例
- 添加新的测试用例，覆盖新功能

### 6.4 测试文档
- 为测试用例添加文档，说明测试的目的和方法
- 记录测试结果，便于分析和问题定位
- 维护测试覆盖情况，确保关键功能得到测试

### 6.5 测试环境
- 保持测试环境的一致性
- 使用模拟对象，减少对外部依赖的影响
- 确保测试环境与生产环境相似

## 7. 测试流程

### 7.1 测试计划
- 制定测试计划，明确测试目标和范围
- 确定测试用例，覆盖主要功能和场景
- 安排测试时间和资源

### 7.2 测试执行
- 运行测试用例，记录测试结果
- 分析测试失败的原因，修复问题
- 重新运行测试，确保问题已解决

### 7.3 测试报告
- 生成测试报告，总结测试结果
- 分析测试覆盖率，补充缺失的测试
- 提出改进建议，提高测试质量

### 7.4 测试回顾
- 回顾测试过程，总结经验教训
- 优化测试流程，提高测试效率
- 改进测试用例，提高测试质量