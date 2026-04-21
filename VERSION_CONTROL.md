# NVMagUI 版本控制规范

## 1. 分支管理

### 1.1 分支类型
- **main**: 主分支，包含稳定的代码
- **develop**: 开发分支，包含正在开发的代码
- **feature/**: 功能分支，用于开发新功能
- **bugfix/**:  bug 修复分支，用于修复 bug
- **hotfix/**: 热修复分支，用于紧急修复生产环境的问题

### 1.2 分支命名规范
- **功能分支**: `feature/feature-name`
- **bug 修复分支**: `bugfix/bug-description`
- **热修复分支**: `hotfix/hotfix-description`

### 1.3 分支管理流程
- 从 `develop` 分支创建功能分支
- 功能开发完成后，合并回 `develop` 分支
- 当 `develop` 分支稳定后，合并到 `main` 分支
- 紧急修复从 `main` 分支创建热修复分支，修复完成后合并回 `main` 和 `develop` 分支

## 2. 提交规范

### 2.1 提交信息格式
- 提交信息应包含标题、正文和脚注
- 标题应简洁明了，不超过 50 个字符
- 正文应详细描述提交的内容和原因
- 脚注应包含相关的 issue 编号或其他参考信息

### 2.2 提交信息结构
```
<type>(<scope>): <subject>

<body>

<footer>
```

### 2.3 提交类型
- **feat**: 新功能
- **fix**: bug 修复
- **docs**: 文档更新
- **style**: 代码风格修改
- **refactor**: 代码重构
- **test**: 测试代码修改
- **chore**: 构建或依赖更新

### 2.4 提交示例
```
feat(config): 添加新的设备配置项

添加了对新设备的配置支持，包括通信参数和硬件参数的配置

Issue: #123
```

## 3. 代码审查

### 3.1 代码审查流程
- 提交代码前应进行自我审查
- 提交代码后应创建 pull request
- 至少需要一位 reviewer 审查代码
- 审查通过后才能合并代码

### 3.2 代码审查要点
- 代码风格是否符合规范
- 代码逻辑是否正确
- 代码是否有潜在的问题
- 代码是否有足够的注释和文档
- 代码是否通过测试

## 4. 版本标签

### 4.1 版本号格式
- 使用语义化版本号：`MAJOR.MINOR.PATCH`
- **MAJOR**: 不兼容的 API 变更
- **MINOR**: 向后兼容的功能添加
- **PATCH**: 向后兼容的 bug 修复

### 4.2 版本标签管理
- 发布新版本时应创建版本标签
- 版本标签应与 `main` 分支的提交对应
- 版本标签应包含版本号和发布日期

### 4.3 版本发布流程
- 从 `develop` 分支合并到 `main` 分支
- 在 `main` 分支创建版本标签
- 发布版本并更新版本号

## 5. 版本控制最佳实践

### 5.1 提交频率
- 提交应保持小而频繁
- 每个提交应专注于一个特定的功能或修复
- 避免一次性提交大量修改

### 5.2 提交信息
- 提交信息应清晰、准确
- 提交信息应描述做了什么，为什么做
- 提交信息应避免使用模糊的语言

### 5.3 分支管理
- 定期清理无用的分支
- 保持分支的整洁和有序
- 避免长期存在的功能分支

### 5.4 代码审查
- 代码审查应及时进行
- 代码审查应提供具体的反馈
- 代码审查应关注代码质量和安全性

### 5.5 版本发布
- 版本发布应计划和协调
- 版本发布应进行充分的测试
- 版本发布应提供发布说明

## 6. 版本控制工具

### 6.1 Git 配置
- 设置用户名称和邮箱
- 配置 Git 编辑器
- 配置 Git 别名

### 6.2 Git 命令
- **git checkout**: 切换分支
- **git branch**: 管理分支
- **git commit**: 提交更改
- **git push**: 推送更改
- **git pull**: 拉取更改
- **git merge**: 合并分支
- **git tag**: 管理标签

### 6.3 Git 工作流
- **Feature Branch Workflow**: 功能分支工作流
- **Gitflow Workflow**: Gitflow 工作流
- **Pull Request Workflow**: Pull Request 工作流

## 7. 版本控制示例

### 7.1 创建功能分支
```bash
git checkout develop
git pull
git checkout -b feature/new-feature
```

### 7.2 提交更改
```bash
git add .
git commit -m "feat(new-feature): 添加新功能"
```

### 7.3 推送分支
```bash
git push origin feature/new-feature
```

### 7.4 创建 Pull Request
- 在 GitHub 或 GitLab 上创建 Pull Request
- 选择目标分支为 develop
- 填写 Pull Request 描述

### 7.5 合并分支
```bash
git checkout develop
git pull
git merge feature/new-feature
git push origin develop
```

### 7.6 创建版本标签
```bash
git checkout main
git pull
git merge develop
git tag -a v1.0.0 -m "版本 1.0.0"
git push origin v1.0.0
```

## 8. 版本控制注意事项

### 8.1 忽略文件
- 使用 .gitignore 文件忽略不需要版本控制的文件
- 忽略临时文件、日志文件、构建产物等
- 忽略敏感信息，如密码、密钥等

### 8.2 冲突解决
- 遇到冲突时应及时解决
- 解决冲突时应保持代码的一致性
- 解决冲突后应进行测试

### 8.3 代码回滚
- 当发现问题时应及时回滚代码
- 回滚代码应谨慎，避免影响其他功能
- 回滚后应进行测试，确保系统正常运行

### 8.4 版本历史
- 保持版本历史的清晰和有序
- 避免使用 git commit --amend 等命令修改已推送的提交
- 避免使用 git rebase 等命令重写历史