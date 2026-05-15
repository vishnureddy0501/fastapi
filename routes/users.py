from typing import List
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from database import get_database

router = APIRouter()

@router.get("/users")
def get_users(db = Depends(get_database)):
    users = list(db.users.find())

    for user in users:
        user["_id"] = str(user["_id"])

    return users

class User(BaseModel):
    name: str
    father: str
    mother: str

@router.post("/create-user")
def create_user(user: User, db = Depends(get_database)):
    user_dict = user.model_dump()   # convert to dict
    result = db.users.insert_one(user_dict) # model_dump used to convert to dict.
    user_dict["_id"] = str(result.inserted_id)
    return user_dict

@router.post("/create-many-users")
def create_user(users: List[User], db = Depends(get_database)):
    users_dict = [user.model_dump() for user in users]   # convert to dict
    result = db.users.insert_many(users_dict) # model_dump used to convert to dict.
    for index, (id, item) in enumerate(zip(result.inserted_ids, users_dict)):
        users_dict[index]["_id"] = str(id)
    return users_dict


@router.get("/")
def create_user(db = Depends(get_database)):
    users = list(db["users-mongodb"].find()) # model_dump used to convert to dict.
    # convert ObjectId to string
    for user in users:
        user["_id"] = str(user["_id"])
    return { "data": users}