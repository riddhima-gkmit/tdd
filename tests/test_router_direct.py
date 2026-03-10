from fastapi import HTTPException
from sqlalchemy import select

from src.models import Todo, User
from src.router import (
    create_todo,
    create_user,
    delete_todo,
    delete_user,
    read_todo,
    read_todos,
    read_user,
    read_users,
    update_todo,
    update_user,
    user_registration,
)
from src.schemas import TodoCreate, TodoUpdate, UserCreate, UserUpdate


async def test_user_registration_direct(test_db, sample_user):
    user_in = UserCreate(**sample_user)
    result = await user_registration(user_in, test_db)

    assert result["message"].startswith("User registered")

    db_result = await test_db.execute(
        select(User).where(User.username == sample_user["username"])
    )
    db_user = db_result.scalar_one_or_none()
    assert db_user is not None


async def test_create_user_direct(test_db, sample_user):
    user_in = UserCreate(**sample_user)
    db_user = await create_user(user_in, test_db)

    assert isinstance(db_user, User)
    assert db_user.username == sample_user["username"]
    assert db_user.email == sample_user["email"]
    assert db_user.is_verified is True


async def test_read_users_direct(test_db, test_user):
    users = await read_users(test_db)

    assert len(users) == 1
    assert users[0].id == test_user.id


async def test_update_user_direct(test_db, test_user):
    user_update = UserUpdate(username="updated", email="updated@example.com")
    updated_user = await update_user(test_user.id, user_update, test_db)

    assert isinstance(updated_user, User)
    assert updated_user.username == "updated"
    assert updated_user.email == "updated@example.com"


async def test_read_user_not_found_direct(test_db):
    try:
        await read_user(9999, test_db)
    except HTTPException as exc:
        assert exc.status_code == 404
        assert exc.detail == "User not found"


async def test_update_user_not_found_direct(test_db):
    user_update = UserUpdate(username="new", email="new@example.com")
    try:
        await update_user(9999, user_update, test_db)
    except HTTPException as exc:
        assert exc.status_code == 404
        assert exc.detail == "User not found"


async def test_delete_user_not_found_direct(test_db):
    try:
        await delete_user(9999, test_db)
    except HTTPException as exc:
        assert exc.status_code == 404
        assert exc.detail == "User not found"


async def test_delete_user_direct(test_db, test_user):
    await delete_user(test_user.id, test_db)
    deleted = await test_db.get(User, test_user.id)
    assert deleted is None


async def test_create_todo_direct(test_db, sample_todo):
    todo_in = TodoCreate(**sample_todo)
    todo = await create_todo(todo_in, test_db)

    assert isinstance(todo, Todo)
    assert todo.title == sample_todo["title"]


async def test_read_todos_direct(test_db, sample_todo):
    todo = Todo(
        title=sample_todo["title"],
        description=sample_todo["description"],
        completed=sample_todo["completed"],
    )
    test_db.add(todo)
    await test_db.commit()

    todos = await read_todos(test_db)
    assert len(todos) == 1
    assert todos[0].title == sample_todo["title"]


async def test_read_todo_not_found_direct(test_db):
    try:
        await read_todo(9999, test_db)
    except HTTPException as exc:
        assert exc.status_code == 404
        assert exc.detail == "Todo not found"


async def test_update_todo_partial_direct(test_db, sample_todo):
    todo = Todo(
        title=sample_todo["title"],
        description=sample_todo["description"],
        completed=sample_todo["completed"],
    )
    test_db.add(todo)
    await test_db.commit()
    await test_db.refresh(todo)

    update_data = TodoUpdate(title="Updated title")
    updated = await update_todo(todo.id, update_data, test_db)

    assert updated.title == "Updated title"
    assert updated.description == sample_todo["description"]
    assert updated.completed == sample_todo["completed"]


async def test_update_todo_not_found_direct(test_db):
    update_data = TodoUpdate(title="Updated title")
    try:
        await update_todo(9999, update_data, test_db)
    except HTTPException as exc:
        assert exc.status_code == 404
        assert exc.detail == "Todo not found"


async def test_delete_todo_not_found_direct(test_db):
    try:
        await delete_todo(9999, test_db)
    except HTTPException as exc:
        assert exc.status_code == 404
        assert exc.detail == "Todo not found"


async def test_delete_todo_direct(test_db, sample_todo):
    todo = Todo(
        title=sample_todo["title"],
        description=sample_todo["description"],
        completed=sample_todo["completed"],
    )
    test_db.add(todo)
    await test_db.commit()
    await test_db.refresh(todo)

    await delete_todo(todo.id, test_db)
    deleted = await test_db.get(Todo, todo.id)
    assert deleted is None

