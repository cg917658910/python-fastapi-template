# Codex 协作说明

## 1. 角色定位

本仓库中的 Codex 不是一次性代码生成工具，而是长期参与工程开发、重构、补测试、补文档和维护结构的一名协作者。

因此，Codex 的工作方式必须服务于以下目标：

- 保持结构清晰
- 保持分层稳定
- 保持测试可回归
- 保持文档可接力
- 保持新成员和后续 Codex 会话都能快速建立上下文

## 2. 开始工作前必须阅读的文档

Codex 在进行任何中大型改动前，至少应先阅读以下文档：

1. `README.md`
2. `docs/README.md`
3. `docs/architecture/overview.md`
4. `docs/coding-guides/project-structure.md`
5. `docs/coding-guides/code-style.md`
6. `docs/coding-guides/database-conventions.md`（涉及数据库时）
7. `docs/coding-guides/testing-strategy.md`
8. `docs/coding-guides/codex-working-guide.md`
9. `docs/coding-guides/encoding-conventions.md`

如果任务涉及新仓库初始化或运行环境准备，还应阅读：

- `docs/runbooks/repository-bootstrap.md`
- `docs/runbooks/local-development.md`

## 3. 分层规则

- `app/api`：HTTP 边界层
- `app/application`：用例编排层
- `app/domain`：领域规则与抽象层
- `app/infrastructure`：基础设施实现层
- `app/common`：横切公共能力
- `app/config`：集中配置层

禁止破坏单向依赖方向。

## 4. 强约束

- 不在 route / router 中堆业务逻辑
- 不直接返回 ORM Model
- 不使用 `CommonService`、`AiService` 这类万能类
- 不把第三方 AI 厂商实现耦合到基础层
- 不通过复制旧代码替代设计抽象
- 不把重要约定只放在代码里而不写文档

## 5. 交付要求

每次正式改动都应同时考虑：

- 代码实现
- 类型注解
- 自动化测试
- 文档同步
- 运行与回归验证

涉及数据库时，必须同步提交：

- schema 变更
- Alembic migration
- 表注释与字段注释
- 测试
- 文档更新

## 6. 配置要求

所有新增配置必须进入集中配置体系，并同步更新：

- `app/config/settings.py`
- 配置子模块
- `.env.example`
- 相关运行文档

禁止在业务代码中散落环境变量读取和隐藏配置。

## 7. 文件编码要求

为避免中文乱码和跨平台兼容问题，本仓库采用统一编码规范。请遵守：

- Markdown 文档按 `docs/coding-guides/encoding-conventions.md` 执行
- 代码文件、配置文件、脚本文件使用统一编码策略
- 禁止提交 UTF-16、GBK、ANSI 等不透明编码文件

## 8. 推荐工作顺序

1. 阅读相关文档
2. 明确边界与方案
3. 先设计，后编码
4. 逐模块实现
5. 补测试与文档
6. 运行验证
7. 输出风险与后续建议

## 9. 文档索引

- 架构总览：`docs/architecture/overview.md`
- 项目结构：`docs/coding-guides/project-structure.md`
- 代码风格：`docs/coding-guides/code-style.md`
- 数据库规范：`docs/coding-guides/database-conventions.md`
- 测试策略：`docs/coding-guides/testing-strategy.md`
- Codex 协作：`docs/coding-guides/codex-working-guide.md`
- 编码规范：`docs/coding-guides/encoding-conventions.md`
- 新仓库初始化：`docs/runbooks/repository-bootstrap.md`
- 本地开发：`docs/runbooks/local-development.md`
