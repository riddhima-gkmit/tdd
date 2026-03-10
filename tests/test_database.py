from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db


async def test_get_db_yields_async_session():
    db_gen = get_db()
    session = await db_gen.__anext__()

    assert isinstance(session, AsyncSession)

    await session.close()
    try:
        await db_gen.__anext__()
    except StopAsyncIteration:
        pass

