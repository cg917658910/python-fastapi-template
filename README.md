# Python FastAPI 工程母版

这是一个“面向 AI + Codex 开发的 Python FastAPI 工程母版”。

它的目标不是提供某个具体业务的示例实现，而是提供一套可直接用于新仓库初始化的标准工程起点，用于支撑长期维护、持续迭代、多人协作和 Codex 接力开发。

## 1. 母版定位

本母版优先解决以下问题：

- 如何构建一个结构清晰的 FastAPI 工程
- 如何让配置、日志、数据库、缓存、测试、迁移具备统一基线
- 如何让 AI 能力作为可选扩展，而不污染核心工程层
- 如何让开发者与 Codex 都能快速建立上下文并稳定协作

因此，这个仓库首先是 Python FastAPI 工程模板，其次才是 AI 场景友好的扩展底座。

## 2. 技术基线

- Python 3.11+
- FastAPI
- Pydantic v2 / pydantic-settings
- SQLAlchemy 2.x
- Alembic
- MySQL（优先）
- Redis
- pytest
- Ruff
- mypy
- uv

## 3. 仓库结构

```text
app/
├─ api/
├─ application/
├─ domain/
├─ infrastructure/
├─ common/
├─ config/
└─ main.py

tests/
docs/
scripts/
migrations/
```

详细结构说明见：

- `docs/coding-guides/project-structure.md`

## 4. 新仓库初始化指引

当你基于本母版启动一个新项目时，推荐按以下顺序完成初始化：

1. 阅读 `docs/README.md`
2. 阅读 `docs/architecture/overview.md`
3. 阅读 `AGENTS.md`
4. 复制 `.env.example` 为 `.env`
5. 使用 `uv sync` 安装依赖
6. 根据项目需要修改 `app/config/settings.py` 与 `.env.example`
7. 根据项目需要创建第一个业务模块，并同步补齐测试与文档
8. 如果涉及数据库，补充 ORM、migration、表注释和字段注释

完整步骤见：

- `docs/runbooks/repository-bootstrap.md`
- `docs/runbooks/local-development.md`

## 5. 文档导航

### 5.1 架构文档

- `docs/architecture/overview.md`：母版定位、适用场景、分层与扩展关系

### 5.2 编码规范

- `docs/coding-guides/project-structure.md`：目录结构与模块放置规则
- `docs/coding-guides/code-style.md`：代码风格、命名、异常与禁止事项
- `docs/coding-guides/database-conventions.md`：数据库设计与迁移约定
- `docs/coding-guides/testing-strategy.md`：测试分层与回归策略
- `docs/coding-guides/codex-working-guide.md`：Codex 协作开发要求
- `docs/coding-guides/encoding-conventions.md`：编码与文件格式规范

### 5.3 运行手册

- `docs/runbooks/local-development.md`：本地启动与质量检查
- `docs/runbooks/repository-bootstrap.md`：新仓库初始化流程

### 5.4 文档入口

- `docs/README.md`：docs 目录导航入口

## 6. 当前包含的基础能力

- FastAPI 应用工厂
- 路由注册机制
- 健康检查接口
- 统一响应结构
- 全局异常处理
- 结构化日志
- 数据库连接与 Session 管理
- ORM Base
- Alembic 初始化环境
- Redis 基础占位封装
- pytest 基础测试骨架
- AI 扩展端口与 noop 适配器

## 7. 重要约束

- 不在 router 中堆业务逻辑
- 不使用“万能 service”包打天下
- 不将 ORM Model 直接暴露给 API
- 不把 AI 厂商实现写进基础层
- 所有重要约束必须写入文档，而不是隐含约定

## 8. 编码与文件格式说明

为避免 Windows 环境中的中文乱码问题，本仓库对文档和代码文件采用统一编码规范。详细规则见：

- `docs/coding-guides/encoding-conventions.md`

## 9. 快速开始

1. 安装 uv
2. 复制 `.env.example` 为 `.env`
3. 执行 `uv sync`
4. 启动服务：`uv run python scripts/dev/run_local.py`
5. 运行检查：`uv run python scripts/ci/run_checks.py`
### Python 依赖安装
1. 创建虚拟环境（可选）
   - Windows PowerShell: `python -m venv .venv-3.11`
2. 安装依赖
   - 运行时依赖：`python -m pip install -r requirements.txt`
   - 开发与测试依赖：`python -m pip install -r requirements-dev.txt`

## 10. 说明

- 本仓库不包含具体业务领域代码
- 本仓库不包含具体 AI 厂商 SDK 接入实现
- 本仓库是工程底座，不是 Demo 项目
