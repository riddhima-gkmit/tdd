from src.models import Todo


async def test_create_todo(client, test_db, sample_todo):
    """Test POST /todos"""
    response = await client.post("/todos", json=sample_todo)

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == sample_todo["title"]
    assert data["description"] == sample_todo["description"]
    assert data["completed"] is False
    assert "id" in data

    db_todo = await test_db.get(Todo, data["id"])
    assert db_todo is not None
    assert db_todo.title == sample_todo["title"]


async def test_get_all_todos(client, test_db, sample_todo):
    """Test GET /todos"""
    todo1 = Todo(
        title=sample_todo["title"],
        description=sample_todo["description"],
        completed=sample_todo["completed"],
    )
    todo2 = Todo(
        title="Walk the dog",
        description="Take the dog for a walk in the evening",
        completed=False,
    )
    test_db.add_all([todo1, todo2])
    await test_db.flush()

    response = await client.get("/todos")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2


async def test_get_todo_by_id(client, test_db, sample_todo):
    """Test GET /todos/{todo_id}"""
    todo = Todo(
        title=sample_todo["title"],
        description=sample_todo["description"],
        completed=sample_todo["completed"],
    )
    test_db.add(todo)
    await test_db.flush()
    await test_db.refresh(todo)

    get_resp = await client.get(f"/todos/{todo.id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["id"] == todo.id
    assert get_resp.json()["title"] == sample_todo["title"]

    not_found_resp = await client.get("/todos/999")
    assert not_found_resp.status_code == 404


async def test_update_todo(client, test_db, sample_todo):
    """Test PUT /todos/{todo_id}"""
    todo = Todo(
        title=sample_todo["title"],
        description=sample_todo["description"],
        completed=sample_todo["completed"],
    )
    test_db.add(todo)
    await test_db.flush()
    await test_db.refresh(todo)

    updated_data = {
        "title": "Buy groceries",
        "description": "Milk, eggs, and bread",
        "completed": True,
    }
    update_resp = await client.put(f"/todos/{todo.id}", json=updated_data)

    assert update_resp.status_code == 200
    assert update_resp.json()["title"] == "Buy groceries"
    assert update_resp.json()["completed"] is True

    await test_db.refresh(todo)
    assert todo.title == "Buy groceries"
    assert todo.completed is True

    not_found_resp = await client.put("/todos/999", json=updated_data)
    assert not_found_resp.status_code == 404


async def test_delete_todo(client, test_db, sample_todo):
    """Test DELETE /todos/{todo_id}"""
    todo = Todo(
        title=sample_todo["title"],
        description=sample_todo["description"],
        completed=sample_todo["completed"],
    )
    test_db.add(todo)
    await test_db.flush()
    await test_db.refresh(todo)

    delete_resp = await client.delete(f"/todos/{todo.id}")
    assert delete_resp.status_code == 204
    assert delete_resp.content == b""

    db_todo = await test_db.get(Todo, todo.id)
    assert db_todo is None

    not_found_resp = await client.delete("/todos/999")
    assert not_found_resp.status_code == 404
