# NVMagUI 迭代编码规则 - 产品需求文档

## Overview
- **Summary**: 制定一套完整的迭代编码规则，用于指导 NVMagUI 项目的后续开发和维护。
- **Purpose**: 确保项目在迭代过程中保持代码质量、架构一致性和可维护性。
- **Target Users**: 参与 NVMagUI 项目开发的所有开发者。

## Goals
- 建立统一的代码风格和编码规范
- 确保模块间的低耦合高内聚
- 提供清晰的目录结构和文件命名约定
- 制定标准化的开发流程和测试规范
- 建立版本控制和代码审查机制

## Non-Goals (Out of Scope)
- 重构现有功能代码（除非必要）
- 引入新的依赖库（除非有充分理由）
- 改变项目的基本架构和核心功能

## Background & Context
NVMagUI 是一个基于 PySide6 的金刚石磁探测器自动化实验控制程序，包含多个功能模块：
- 设备管理面板
- 示波器模式（AC/DC）
- 锁相放大器模式
- CW谱数据采集
- PID控制模式
- 激光解调相消相位优化

项目使用 Python 3.8+，依赖 numpy、PySide6、pyqtgraph 等库，采用模块化设计和状态管理机制。

## Functional Requirements
- **FR-1**: 代码风格规范 - 制定统一的代码风格和命名约定
- **FR-2**: 目录结构规范 - 明确项目的目录结构和文件组织
- **FR-3**: 模块化设计规范 - 确保模块间的低耦合高内聚
- **FR-4**: 配置管理规范 - 标准化配置文件的使用和管理
- **FR-5**: 日志系统规范 - 统一日志记录的格式和级别
- **FR-6**: 错误处理规范 - 标准化异常处理和错误提示
- **FR-7**: 测试规范 - 建立单元测试和集成测试机制
- **FR-8**: 版本控制规范 - 制定 Git 分支管理和提交规范

## Non-Functional Requirements
- **NFR-1**: 代码可读性 - 确保代码易于理解和维护
- **NFR-2**: 性能优化 - 确保程序运行流畅，特别是在数据采集和处理时
- **NFR-3**: 可扩展性 - 便于添加新功能和支持新设备
- **NFR-4**: 兼容性 - 确保在不同环境下的稳定运行
- **NFR-5**: 安全性 - 保护设备和数据的安全

## Constraints
- **Technical**: Python 3.8+，PySide6 6.8.0+，pyqtgraph 0.13.0+
- **Business**: 保持与现有硬件设备的兼容性
- **Dependencies**: 尽量使用项目已有的依赖库，避免引入新的依赖

## Assumptions
- 开发者熟悉 Python 和 PySide6 框架
- 项目将继续使用现有的架构和核心功能
- 迭代开发将基于现有代码进行扩展和优化

## Acceptance Criteria

### AC-1: 代码风格规范
- **Given**: 开发者编写新代码
- **When**: 遵循代码风格规范
- **Then**: 代码风格一致，易于阅读和维护
- **Verification**: `human-judgment`

### AC-2: 目录结构规范
- **Given**: 开发者添加新文件或模块
- **When**: 遵循目录结构规范
- **Then**: 项目结构清晰，文件组织合理
- **Verification**: `human-judgment`

### AC-3: 模块化设计规范
- **Given**: 开发者实现新功能
- **When**: 遵循模块化设计规范
- **Then**: 模块间耦合度低，内聚度高
- **Verification**: `human-judgment`

### AC-4: 配置管理规范
- **Given**: 开发者添加新配置项
- **When**: 遵循配置管理规范
- **Then**: 配置项管理统一，易于维护
- **Verification**: `programmatic`

### AC-5: 日志系统规范
- **Given**: 开发者添加日志记录
- **When**: 遵循日志系统规范
- **Then**: 日志格式统一，级别合理
- **Verification**: `programmatic`

### AC-6: 错误处理规范
- **Given**: 开发者处理异常情况
- **When**: 遵循错误处理规范
- **Then**: 异常处理合理，错误提示清晰
- **Verification**: `human-judgment`

### AC-7: 测试规范
- **Given**: 开发者实现新功能
- **When**: 遵循测试规范
- **Then**: 功能有相应的测试用例
- **Verification**: `programmatic`

### AC-8: 版本控制规范
- **Given**: 开发者提交代码
- **When**: 遵循版本控制规范
- **Then**: 提交信息清晰，分支管理合理
- **Verification**: `human-judgment`

## Open Questions
- [ ] 是否需要引入自动化测试工具？
- [ ] 是否需要制定更详细的性能优化指南？
- [ ] 是否需要建立代码审查流程？