from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import connect_to_mongo, close_mongo_connection
from routes.users import router as users_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    connect_to_mongo()
    print("Connected to MongoDB")

    yield  # Application runs here

    # Shutdown logic
    close_mongo_connection()
    print("MongoDB connection closed")


app = FastAPI(lifespan=lifespan)
app.include_router(users_router)