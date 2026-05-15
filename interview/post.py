from typing import Optional
from fastapi import FastAPI
from fastapi import Query
from fastapi import HTTPException
from pydantic import BaseModel

app = FastAPI()

posts = [{ "name": "post 1", "id": 0, "count": 10}, { "name": "post 2", "id": 1, "count": 20}]
@app.get("/posts")
def get_posts():
    return {"data": posts}


def findPost(id):
    for post in posts:
        if (post["id"] == id):
            return post
        else:
            return None

@app.get("/post-detail/{id}")
def post_detail(id: int):  # 👈 make it int
    post = findPost(id)

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return {"data": post}

class Item(BaseModel):
    name: str
    count: int
    published: Optional[bool] = True
    # published: bool = True this and published: Optional[bool] = True are same.
    # if published is not present then default value is considered as True

# default status code is 200. if you want some other status codes on the successful api return you can change the status codes like this
@app.post("/create-post", status_code=201)
def create_post(data: Item):
    new_post = {
        "id": len(posts) + 1,
        **data.model_dump()  # this is like spread operator in javascript
    }
    posts.append(new_post)
    return new_post

def findPostByIndex(id):
    for index, post in enumerate(posts):
        if (post["id"] is id):
            return index

@app.delete("/delete-post/{id}")
def delete_post(id: int):
    index = findPostByIndex(id)
    print(index)
    if index  != -1:
        posts.pop(index)
    return { "id": id, "detail": "post deleted successfully"}