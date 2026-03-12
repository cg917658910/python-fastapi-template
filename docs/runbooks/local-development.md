# 本地开发手册

## 1. 目标

本文档说明如何在本地启动本工程母版，以及如何执行基础质量检查。

如果你是基于本母版初始化一个新仓库，请先阅读：

- `repository-bootstrap.md`

## 2. 环境准备

1. 复制 `.env.example` 为 `.env`
2. 使用 `uv sync` 安装依赖
3. 确认本地数据库与 Redis 配置

## 3. 启动服务

执行：

- `uv run python scripts/dev/run_local.py`

## 4. 质量检查

执行：

- `uv run python scripts/ci/run_checks.py`

该脚本默认执行：

- Ruff
- mypy
- pytest

## 5. 健康检查接口

- `GET /api/v1/system/health/live`
- `GET /api/v1/system/health/ready`

## 6. 相关文档

- `../README.md`
- `repository-bootstrap.md`
- `../coding-guides/testing-strategy.md`
- `../coding-guides/encoding-conventions.md`
