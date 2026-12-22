# Database Migrations (Alembic)

- Manage the schema with **Alembic**; **never** change the schema by hand on the DB.
- Every schema change = **one new revision**, with a meaningful message (`-m "add transaction table"`).
- Prefer **`--autogenerate`** from the SQLAlchemy metadata, and **review** the generated file before running it.
- **Never edit** a migration that has been applied or committed; create a new revision instead.
- `alembic/env.py` points to the models' `target_metadata` and reads the URL from config (not hardcoded).
- Apply with `alembic upgrade head`; see history with `alembic history`.
- Models and migrations must stay in sync — `--autogenerate` reporting "no changes" means they match.
