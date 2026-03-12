# 新仓库初始化指引

## 1. 目标

本文档用于指导团队基于本母版创建一个新的 Python FastAPI 项目仓库，并确保项目从第一天起就具备统一结构、统一规范和可持续协作能力。

## 2. 初始化原则

新项目初始化时，应坚持以下原则：

- 先基于母版扩展，不复制旧业务代码
- 先建立结构与规范，再逐步填充业务模块
- 先把工程底座搭稳，再接入 AI 或复杂业务能力
- 先明确模块边界，再开始大规模编码

## 3. 初始化步骤

### 3.1 复制母版并重命名项目

创建新仓库后，首先根据实际项目修改以下内容：

- `README.md` 中的项目名称和说明
- `.env.example` 中的默认应用名称、数据库名、Redis 配置
- `pyproject.toml` 中的项目元信息
- `app/config/settings.py` 中的默认项目名或环境描述

### 3.2 阅读关键文档

在开始编写业务代码前，团队与 Codex 应统一阅读：

1. `README.md`
2. `docs/README.md`
3. `docs/architecture/overview.md`
4. `docs/coding-guides/project-structure.md`
5. `docs/coding-guides/code-style.md`
6. `docs/coding-guides/testing-strategy.md`
7. `docs/coding-guides/codex-working-guide.md`

### 3.3 准备运行环境

1. 复制 `.env.example` 为 `.env`
2. 安装依赖：`uv sync`
3. 确认本地数据库与 Redis 配置
4. 启动服务：`uv run python scripts/dev/run_local.py`
5. 运行检查：`uv run python scripts/ci/run_checks.py`

### 3.4 创建第一个业务模块

新增业务模块时，应遵循分层放置原则，例如：

- `app/api/v1/<module>/`
- `app/application/<module>/`
- `app/domain/<module>/`
- `app/infrastructure/persistence/mysql/<module>/`

同时补齐：

- 路由
- 用例编排
- 领域模型或抽象
- 基础设施实现
- 单元测试
- 集成测试
- 模块文档

### 3.5 如涉及数据库

若新增数据表或字段，应同步完成：

- ORM Model
- Alembic migration
- 表注释
- 字段注释
- 必要索引
- 测试
- 数据库文档更新

参考：

- `docs/coding-guides/database-conventions.md`

### 3.6 如涉及 AI 扩展

若项目需要接入 AI 能力，应遵守：

- 先定义 application 层端口
- 再在 infrastructure 层实现适配器
- 不将具体厂商 SDK 耦合到核心层
- 保证 AI 能力可替换、可禁用、可测试

## 4. 初始化后的首次检查清单

项目初始化完成后，至少检查以下项目：

- 服务是否能正常启动
- 健康检查接口是否正常返回
- 测试是否能执行
- Ruff 与 mypy 是否通过
- 文档引用关系是否有效
- `.env.example` 是否与 `settings` 保持一致
- 是否尚未引入任何业务专有代码污染基础层

## 5. 推荐的首次提交范围

建议新仓库的首次提交聚焦于以下内容：

- 母版代码骨架
- 基础配置
- 文档体系
- 测试基线
- 启动与检查脚本

不建议在首次提交中就混入大量业务逻辑。

## 6. Codex 使用建议

在新仓库刚创建时，建议先让 Codex 协助完成以下工作：

- 对齐项目命名与环境变量
- 创建首个业务模块骨架
- 补充数据库初始表结构
- 补充模块测试与文档
- 做一次结构自检

不要在仓库刚初始化时就让 Codex 跨多个无关模块大规模生成代码。

## 7. 编码与文档注意事项

- 中文文档遵守 `docs/coding-guides/encoding-conventions.md`
- 代码与配置文件使用统一编码策略
- 所有重要约束必须写入文档，不依赖隐式口头约定

## 8. 结论

一个新项目是否能长期维护，往往不取决于第一天写了多少业务代码，而取决于第一天是否把工程底座、协作约束和回归机制建立起来。

本母版的职责，就是让这件事成为默认起点。
