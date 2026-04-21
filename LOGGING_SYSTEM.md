# NVMagUI 日志系统规范

## 1. 日志级别

### 1.1 日志级别定义
- **DEBUG**: 详细的调试信息，用于开发和调试
- **INFO**: 一般信息，用于记录程序的正常运行状态
- **WARNING**: 警告信息，用于记录可能的问题
- **ERROR**: 错误信息，用于记录程序错误
- **CRITICAL**: 严重错误信息，用于记录导致程序终止的错误

### 1.2 日志级别使用规范
- **DEBUG**: 仅在开发和调试时使用，记录详细的调试信息
- **INFO**: 记录程序的正常运行状态，如设备连接、实验开始/结束等
- **WARNING**: 记录可能的问题，如配置项缺失、设备状态异常等
- **ERROR**: 记录程序错误，如设备通信失败、数据采集异常等
- **CRITICAL**: 记录严重错误，如程序崩溃、系统故障等

## 2. 日志格式

### 2.1 日志格式定义
- 日志格式应包含时间戳、日志级别、模块名称和日志消息
- 日志格式应统一，便于阅读和分析
- 日志格式示例：`%(asctime)s - [%(levelname)s] - %(name)s - %(message)s`

### 2.2 时间戳格式
- 时间戳应包含年、月、日、时、分、秒
- 时间戳格式示例：`2023-07-01 12:00:00,000`

## 3. 日志输出

### 3.1 控制台输出
- 日志应输出到控制台，便于实时查看
- 控制台输出应使用彩色显示，区分不同级别的日志
- 控制台输出的日志级别应设置为 INFO 及以上

### 3.2 文件输出
- 日志应输出到文件，便于后续分析
- 日志文件应存放在 `log/` 目录中
- 日志文件应按日期命名，便于管理
- 日志文件的日志级别应设置为 DEBUG 及以上

### 3.3 UI 输出
- 日志应输出到程序界面的日志窗口
- 界面输出的日志级别应设置为 INFO 及以上
- 界面输出的日志应分类显示，如信息日志和调试日志

## 4. 日志记录规范

### 4.1 日志内容
- 日志内容应清晰、准确，便于理解
- 日志内容应包含必要的上下文信息
- 日志内容应避免敏感信息，如密码、密钥等

### 4.2 日志记录位置
- 关键操作应记录日志，如设备连接、实验开始/结束、配置修改等
- 异常处理应记录日志，如设备通信失败、数据采集异常等
- 重要状态变更应记录日志，如系统状态切换、设备状态变更等

### 4.3 日志记录方式
- 使用 `logging` 模块进行日志记录
- 为不同的模块创建不同的 logger
- 使用适当的日志级别进行记录

## 5. 日志系统配置

### 5.1 日志系统初始化
- 日志系统应在程序启动时初始化
- 日志系统应配置控制台输出和文件输出
- 日志系统应设置合理的日志级别

### 5.2 日志文件管理
- 日志文件应定期清理，避免占用过多磁盘空间
- 日志文件应压缩存储，减少存储空间
- 日志文件应保留一定的历史记录，便于问题追溯

## 6. 日志系统示例

### 6.1 日志系统初始化
```python
def setup_logging(log_path):
    """设置日志系统
    
    Args:
        log_path (str): 日志文件路径
    """
    # 确保 log 目录存在
    log_dir = os.path.dirname(log_path)
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    # 添加控制台输出
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setLevel(logging.INFO)
    stream_handler.setFormatter(logging.Formatter('%(asctime)s - [%(levelname)s] - %(message)s'))
    
    # 添加文件输出
    file_handler = logging.FileHandler(log_path, mode='a', encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter('%(asctime)s - [%(levelname)s] - %(name)s - %(message)s'))
    
    # 配置根 logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)
    root_logger.addHandler(stream_handler)
    root_logger.addHandler(file_handler)

# 使用示例
setup_logging('log/experiment_log.txt')
```

### 6.2 日志记录示例
```python
# 记录信息日志
logging.info("设备连接成功")

# 记录警告日志
logging.warning("配置项缺失，使用默认值")

# 记录错误日志
try:
    # 设备操作
    pass
except Exception as e:
    logging.error(f"设备操作失败: {e}")

# 记录调试日志
logging.debug(f"采集到的数据: {data}")
```

### 6.3 模块级 logger
```python
# 在模块中创建 logger
logger = logging.getLogger(__name__)

# 使用模块级 logger 记录日志
logger.info("模块初始化完成")
logger.debug(f"模块参数: {params}")
```

## 7. 日志系统最佳实践

### 7.1 日志级别使用
- 合理使用不同级别的日志
- 避免过度使用 DEBUG 级别日志
- 确保 ERROR 和 CRITICAL 级别日志包含足够的信息

### 7.2 日志内容
- 日志内容应简洁明了
- 日志内容应包含必要的上下文信息
- 日志内容应避免重复和冗余

### 7.3 日志文件管理
- 定期清理日志文件
- 压缩存储历史日志文件
- 监控日志文件大小，避免占用过多磁盘空间

### 7.4 日志分析
- 定期分析日志文件，发现潜在问题
- 使用日志分析工具，提高分析效率
- 建立日志告警机制，及时发现严重问题