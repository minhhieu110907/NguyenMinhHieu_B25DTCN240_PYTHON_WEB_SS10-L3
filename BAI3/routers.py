from sqlalchemy.orm import Session
from schemas import InventorySchemasRequest,InventorySchemasResponse
from services import create_inventory
from fastapi import APIRouter,status,Depends,HTTPException
from database import get_db
router = APIRouter()

@router.post("/inventories", response_model=InventorySchemasResponse,status_code=status.HTTP_201_CREATED)
def create_new_inventory(inventory:InventorySchemasRequest,db:Session=Depends(get_db)):

    check = create_inventory(db=db,inventory=inventory)

    if check == 1:
        raise HTTPException(400,"Warehouse_code đã tồn tại!")
    
    return check