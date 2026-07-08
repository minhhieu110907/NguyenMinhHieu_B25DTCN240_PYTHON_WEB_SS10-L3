from sqlalchemy.orm import Session
from schemas import InventorySchemasRequest
from models import InventoryModel

def create_inventory(db:Session, inventory:InventorySchemasRequest):
    duplicate_inventory=db.query(InventoryModel).filter(InventoryModel.warehouse_code == inventory.warehouse_code).first()

    if duplicate_inventory is not None:
        return 1
    
    new_inventory = InventoryModel(warehouse_code= inventory.warehouse_code,location=inventory.location)
    db.add(new_inventory)
    db.commit()

    db.refresh(new_inventory)

    return new_inventory
    