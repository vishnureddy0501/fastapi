from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root(): # name that we put here it does not matter.
    return {"message": "welcome to programming"}

# path params
@app.get("/users/{user_id}/posts/{post_id}")
def get_post(user_id: int, post_id: int):
    return {"user_id": user_id, "post_id": post_id}

# query params
# GET /items?limit=5&active=false
@app.get("/items")
def get_items(limit: int = 10, active: bool = True):
    return {"limit": limit, "active": active}


from typing import Optional
# optional query params
# /search?q=fastapi
@app.get("/search")
def search(q: Optional[str] = None):
    return {"query": q}


from fastapi import Query

# query validation
# Invalid input → 422 error automatically
@app.get("/products")
def products(price: int = Query(gt=0, lt=10000)):
    return {"price": price}

