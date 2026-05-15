# another way of handling post
from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

# Request
# PUT /users/10?notify=true
# {
#   "name": "Laptop",
#   "price": 50000
# }

@app.put("/users/{user_id}")
def update_user(
    user_id: int,                  # path
    notify: bool = False,           # query
    item: Item = Body(...),         # body
):
    return {
        "user_id": user_id,
        "notify": notify,
        "item": item,
    }

# above code works without body as well.
# If a parameter is a Pydantic model and is not a path or query param → it is treated as a request body automatically


# Raw body field

from fastapi import Body

# { "password": "secret" }
@app.post("/login")
def login(password: str = Body(...)):
    return {"password": password}
