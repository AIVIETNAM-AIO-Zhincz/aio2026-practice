# Naming Conventions

- `snake_case` — functions, variables, modules, Python files.
- `PascalCase` — class, Pydantic model, SQLAlchemy model.
- `UPPER_SNAKE` — constants.
- Clear names, no ambiguous abbreviations; function names are verbs (`calculate_total`), variable names are nouns.
- Code for each topic: `{ai-branch}/{topic}/`.
- Database tables and columns: `snake_case`, plural table names (`transactions`), foreign keys as `{entity}_id`.
