from pydantic import BaseModel

class InventorySchemasRequest(BaseModel):
    warehouse_code: str
    location: str

class InventorySchemasResponse(BaseModel):
    warehouse_code: str
    location: str


    model_config = {
        "from_attributes":True
    }