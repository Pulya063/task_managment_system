from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.tasks import router as tasks_router
from app.api.users import router as users_router
from app.core.config import get_settings
from app.db.seed import seed_demo_data
from app.db.session import Base, SessionLocal, engine

settings = get_settings()


def create_app(enable_lifespan: bool = True) -> FastAPI:
    @asynccontextmanager
    async def lifespan(_: FastAPI):
        Base.metadata.create_all(bind=engine)
        if settings.seed_demo_data:
            with SessionLocal() as session:
                seed_demo_data(session)
        yield

    app = FastAPI(
        title=settings.app_name,
        version="1.0.0",
        description="Portfolio-ready Task Management System API for QA-focused testing scenarios.",
        lifespan=lifespan if enable_lifespan else None,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(users_router)
    app.include_router(tasks_router)

    @app.get("/")
    def root():
        return {"message": "Task Management System API is running"}

    return app


app = create_app()
