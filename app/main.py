from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.config.config import settings
from app.core.database import engine
from app.models.models import Task
from app.api.routes import routes
# import uvicorn
# import asyncio

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Task.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan, title="CRUD API MANAGER TASK")
app.include_router(routes.router, prefix=f"/{settings.API_VERSION}/task", tags=["tasks"])

# async def main():
#     config_server = uvicorn.Config("main:app", port=8000, log_level="info")
#     server = uvicorn.Server(config_server)
#     await server.serve()
#
# if __name__ == "__main__":
#     asyncio.run(main())