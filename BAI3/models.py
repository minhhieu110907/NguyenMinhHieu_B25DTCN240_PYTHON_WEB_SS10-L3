from database import Base
from sqlalchemy import String, Integer,Column

class InventoryModel(Base):
    __tablename__ = "inventories"
    id = Column(Integer, primary_key=True)
    warehouse_code = Column(String(50), unique=True, nullable=False) # Khóa duy nhất
    location = Column(String(100), nullable=False)