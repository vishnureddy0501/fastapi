from pymongo import MongoClient
from pymongo.database import Database
from typing import Optional
import os

class MongoDB:
    client: Optional[MongoClient] = None

mongodb = MongoDB()

def connect_to_mongo():
    mongodb.client = MongoClient(os.getenv("MONGO_URL", "mongodb+srv://gujjulavishnuvardhanreddy8179:Vishnu123@cluster0.2nbwswo.mongodb.net/fast-api"))
    print("✅ Connected to MongoDB")

def close_mongo_connection():
    if mongodb.client:
        mongodb.client.close()
        print("❌ MongoDB connection closed")

def get_database() -> Database:
    return mongodb.client["fast-api"]