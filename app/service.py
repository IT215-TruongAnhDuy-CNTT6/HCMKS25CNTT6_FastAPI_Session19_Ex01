from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from schemas import WarehouseCreate
from models import Warehouse


def create_warehouse(db : Session, warehouse : WarehouseCreate ):
   
    try:
        new_warehouse =  Warehouse(**warehouse.model_dump())
        db.add(new_warehouse)
        db.commit()
        db.refresh(new_warehouse)
        return new_warehouse
    except SQLAlchemyError: 
        db.rollback()
        raise HTTPException(status_code=500,detail="lỗi không xác định")


def get_warehouse(warehouse_id : int, db: Session):
    warehouse = db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()
    if not warehouse:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="NOT FOUND")
    return warehouse