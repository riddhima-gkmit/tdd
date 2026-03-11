from src.models import User
from sqlalchemy import select
from src.utils import send_verification_mail


async def test_registration(test_db, client, sample_user, mocker):
    mock_send_email = mocker.patch("src.router.send_verification_mail")
    response = await client.post("/register", json=sample_user)
    assert response.status_code == 200
    assert (
        response.json()["message"]
        == "User registered, please verify your account, email sent"
    )
    email = sample_user["email"]
    mock_send_email.assert_called_once_with(email)

    result = await test_db.execute(
        select(User).where(User.username == sample_user["username"])
    )
    db_user = result.scalar_one_or_none()
    assert db_user is not None
    assert db_user.username == sample_user["username"]
    assert db_user.email == sample_user["email"]
    assert db_user.is_verified is not True


async def test_verification_mail(sample_user):
    email = sample_user["email"]
    assert await send_verification_mail(email) is None


async def test_login_success(client, test_user):
    response = await client.post(
        "/login",
        json={"username": test_user.username, "password": "test"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == test_user.username
    assert data["email"] == test_user.email
    assert data["id"] == test_user.id
    assert "hashed_password" not in data


async def test_login_wrong_password(client, test_user):
    response = await client.post(
        "/login",
        json={"username": test_user.username, "password": "wrongpassword"},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid username or password"


async def test_login_user_not_found(client):
    response = await client.post(
        "/login",
        json={"username": "nonexistent", "password": "test"},
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid username or password"
