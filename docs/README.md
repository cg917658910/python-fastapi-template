# 文档导航

## 1. 目的

本文档是 `docs/` 目录的统一入口，用于帮助开发者和 Codex 快速找到当前项目最重要的工程规范与初始化指引。

## 2. 推荐阅读顺序

首次接触本仓库时，建议按以下顺序阅读：

1. `../README.md`
2. `architecture/overview.md`
3. `../AGENTS.md`
4. `coding-guides/project-structure.md`
5. `coding-guides/code-style.md`
6. `coding-guides/testing-strategy.md`
7. `runbooks/repository-bootstrap.md`
8. `runbooks/local-development.md`

如果涉及数据库开发，还应继续阅读：

- `coding-guides/database-conventions.md`

如果涉及中文文档、跨平台文件编辑或编码问题，还应继续阅读：

- `coding-guides/encoding-conventions.md`

## 3. 文档分类

### 3.1 架构文档

- `architecture/overview.md`：母版定位、适用场景、基础层与扩展层关系

### 3.2 编码规范

- `coding-guides/project-structure.md`：项目结构和模块放置规则
- `coding-guides/code-style.md`：代码风格与禁止事项
- `coding-guides/database-conventions.md`：数据库设计与迁移规范
- `coding-guides/testing-strategy.md`：测试分层与回归策略
- `coding-guides/codex-working-guide.md`：Codex 协作开发要求
- `coding-guides/encoding-conventions.md`：编码与文件格式规范

### 3.3 运行手册

- `runbooks/repository-bootstrap.md`：新仓库初始化流程
- `runbooks/local-development.md`：本地开发与质量检查

## 4. 使用原则

- 文档中的工程约束优先于个人习惯
- 重要设计决策应更新到文档，而不是只改代码
- 新增模块、新增表、新增配置时，应同步更新相关规范或运行手册

`docs/` 目录不是可有可无的补充材料，而是工程协作的一部分。
