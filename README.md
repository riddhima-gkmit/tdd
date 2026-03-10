## Todo API (Test-Driven Development)

This project is a small **FastAPI** application for managing users and todos, built using **test-driven development** with **pytest** and **pytest-asyncio**.  
It uses **SQLAlchemy 2.x** with an async SQLite database and Pydantic models.

### Features

- **User management**
  - Register a user (with mocked email verification)
  - Create, list, get, update, and delete users
- **Todo management**
  - Create, list, get, update, and delete todos
- **Async stack**
  - Async SQLAlchemy sessions (`aiosqlite` SQLite backend)
  - FastAPI async endpoints
- **Testing & coverage**
  - Extensive async tests using `pytest-asyncio`
  - High test coverage (100% on `src` modules)

### Project structure

```text
src/
  main.py          # FastAPI app entrypoint, includes routers
  router.py        # User, auth, and todo routes
  database.py      # Async SQLAlchemy engine, session and Base
  models.py        # SQLAlchemy models (User, Todo)
  schemas.py       # Pydantic schemas for requests/responses
  utils.py         # Password hashing, verification, email helper

tests/
  conftest.py          # Shared async fixtures (test DB, client, sample data)
  test_auth.py         # Registration and verification tests
  test_user.py         # User API tests
  test_todos.py        # Todo API tests
  test_database.py     # Database helper tests
  test_router_direct.py# Direct router function tests
```

### Requirements

- Python **3.13** (or compatible with `>=3.13.7` as in `pyproject.toml`)
- Recommended: **uv** or **pip** + virtualenv

### Setup

From the project root:

```bash
# 1. Create and activate a virtual environment (if you haven't already)
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -e .
```

If you use **uv**:

```bash
uv sync
source .venv/bin/activate  # or equivalent for your shell/OS
```

### Running the app

Start the FastAPI app with Uvicorn:

```bash
uvicorn src.main:app --reload
```

Then open the interactive docs:

- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

### Running tests

All tests are under `tests/` and configured via `pyproject.toml`.

Run the full test suite (with coverage enabled by default):

```bash
pytest -v
```

Coverage configuration (in `pyproject.toml`) automatically runs:

- Line coverage for the `src` package
- Terminal report (showing any missing lines)
- HTML report in the `htmlcov/` directory

To open the HTML coverage report:

```bash
open htmlcov/index.html  # macOS
# or:
# xdg-open htmlcov/index.html  # Linux
# start htmlcov\index.html     # Windows
```

### API overview

- **Auth**
  - `POST /register` — register a new user and (mock) send a verification email.

- **Users**
  - `POST /users` — create a verified user.
  - `GET /users` — list all users.
  - `GET /users/{user_id}` — get a single user.
  - `PUT /users/{user_id}` — update username and email.
  - `DELETE /users/{user_id}` — delete a user.

- **Todos**
  - `POST /todos` — create a new todo.
  - `GET /todos` — list all todos.
  - `GET /todos/{todo_id}` — get a single todo.
  - `PUT /todos/{todo_id}` — partial/full update of a todo.
  - `DELETE /todos/{todo_id}` — delete a todo.

### Notes

- The registration email sending is implemented as an async stub (`send_verification_mail`) and is **heavily tested via mocks**, making this project a good reference for mocking async dependencies in FastAPI/pytest.
- The tests use an **in-memory SQLite database** for isolation and speed, while the main app uses a file-based SQLite DB by default (`todos.db`).

