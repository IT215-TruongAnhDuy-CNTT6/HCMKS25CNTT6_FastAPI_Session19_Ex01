from fastapi import FastAPI, Depends , status
from database import Base,engine,get_db
from sqlalchemy.orm import Session
import schemas
import service
app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.post('/warehouses',status_code=status.HTTP_201_CREATED)
def create_warehouse(warehouse: schemas.WarehouseCreate, db : Session = Depends(get_db)):
    return service.create_warehouse(db=db,warehouse=warehouse,)
@app.get("/warehouses/{warehouse_id}",response_model=schemas.WarehouseDetailResponse, status_code=status.HTTP_200_OK)
def get_warehouse(warehouse_id: int, db : Session = Depends(get_db)):
    return service.get_warehouse(db=db,warehouse_id=warehouse_id)