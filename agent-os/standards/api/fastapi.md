# API Conventions (FastAPI)

- Route by resource (`/transactions`, `/budgets`, `/spaces`); use **Pydantic** for request/response schemas.
- Every endpoint returns a clear schema; errors return the right HTTP code (`400/401/403/404/422`).
- **Validate in the schema** (Pydantic), not by hand in scattered places.
- **Auth & RBAC are mandatory on the backend:** every request checks *(does the user have permission X on resource Y in space Z?)* — never trust the client.
- Permissions attach to **(role × space × resource)**, never hardcoded per user.
- Every query filters by **`space_id`** (data isolation between spaces).
- Write an **audit log** for sensitive actions (permission changes, deletes, billing).
- Don't log sensitive data (passwords, tokens, detailed amounts).
