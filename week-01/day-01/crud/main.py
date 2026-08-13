from fastapi import FastAPI, HTTPException, status
from fastapi.responses import Response
from pydantic import BaseModel

app = FastAPI()
state = {"last_id": 0}

class ItemCreate(BaseModel):
    name: str
    price: float

class ItemResponse(BaseModel):
    id: int
    name: str
    price: float

items = []

@app.get("/")
def root():
    return {
        "message": "Welcome to FastAPI"
    }


@app.get("/hello/{name}")
def hello(name: str):
    return {
        "message": f"Hello, {name}!"
    }


@app.get("/items", response_model=list[ItemResponse])
def get_items(min_price: float | None = None):
    if min_price is None:
        return items

    return [item for item in items if item.price >= min_price]


@app.post("/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(item: ItemCreate):
    state['last_id'] += 1
    new_id = state['last_id']
    response_item = ItemResponse(
        id = new_id,
        name = item.name,
        price = item.price
    )
    items.append(response_item)

    return response_item

@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    for item in items:
        if item.id == item_id:
            return item
    
    raise HTTPException(
        status_code=404,
        detail=f"No item found with id {item_id}"
    )

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for item in items:
        if item.id == item_id:
            items.remove(item)
            return Response(status_code=status.HTTP_204_NO_CONTENT)
    
    raise HTTPException(
        status_code=404,
        detail=f"No item found with id {item_id}"
    )