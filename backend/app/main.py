# -*- coding: utf-8 -*-

from contextlib import asynccontextmanager

from app.database import close_db, connect_db
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_db()
    yield
    await close_db()


app = FastAPI(title="GuruSup Challenge", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok"}


# Import and register routers after app creation to avoid circular imports
from app.channels.api.router import router as api_channel_router  # noqa: E402
from app.routes.threads import router as threads_router  # noqa: E402
from app.channels.websocket.router import router as websocket_router  # noqa: E402

app.include_router(api_channel_router)
app.include_router(threads_router)
app.include_router(websocket_router)
