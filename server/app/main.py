import logging
import asyncio
from typing import Annotated

from contextlib import asynccontextmanager

from fastapi import FastAPI, Query, Depends
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.ext.asyncio import AsyncSession

from .schemas.chat import GeneratedStory, StoryRequest
from .schemas.weather import WeatherQuery

from .services.redis_service.redis_client import redis_ping
from .services.gemini_service.gemini import generate_story
from .services.weather_service.weather_service import getWeather
from .services.db_service.database import engine, Base, get_session
from .services.db_service.models import Story

@asynccontextmanager
async def lifespan(app):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "AI Adventures API is running!"}

@app.get("/weather")
async def get_weather(query: Annotated[WeatherQuery, Query()]):
    return await getWeather(query)

@app.get("/health/redis")
async def health_redis():
    return {"redis": await redis_ping()}

@app.post("/create", response_model=GeneratedStory)
async def create_story(payload: StoryRequest, session: AsyncSession = Depends(get_session)):
    story = await asyncio.to_thread(generate_story, payload)
    story_obj = Story(
        character_name=payload.characterName,
        genre=payload.genre,
        world=payload.world,
        mood=payload.mood,
        description=payload.description,
        steps=payload.steps,
        title=story["title"],
        pages=story["pages"]
    )
    
    session.add(story_obj)
    await session.commit()
    return story



