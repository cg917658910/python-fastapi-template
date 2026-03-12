# Alembic Migrations

This template keeps database schema changes in Alembic revisions under `migrations/versions/`.

Common commands:

- Generate revision: `uv run alembic revision -m "create example table"`
- Upgrade: `uv run alembic upgrade head`
- Downgrade one step: `uv run alembic downgrade -1`
