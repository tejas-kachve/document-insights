import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_create_document():
    async with AsyncClient(app=app,base_url="http://test") as ac:
        res=await ac.post("/documents",json={
            "user_id":"1",
            "title":"Test",
            "content":"hello world"
        })

        assert res.status_code==201
