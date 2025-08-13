from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from . import models, schemas, crud
from .database import SessionLocal, engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Order Management API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/orders/", response_model=schemas.OrderOut)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    return crud.create_order(db, order)

@app.get("/orders/", response_model=List[schemas.OrderOut])
def list_orders(
    client: Optional[str] = None,
    status: Optional[models.StatusEnum] = None,
    date_from: Optional[datetime] = None,
    date_to: Optional[datetime] = None,
    db: Session = Depends(get_db)
):
    return crud.get_orders(db, client, status, date_from, date_to)

@app.patch("/orders/{order_id}/status", response_model=schemas.OrderOut)
def update_status(order_id: int, status: schemas.OrderUpdateStatus, db: Session = Depends(get_db)):
    order = crud.update_order_status(db, order_id, status.status)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.delete("/orders/{order_id}")
def delete_order(order_id: int, db: Session = Depends(get_db)):
    order = crud.delete_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"detail": "Order deleted"}

@app.get("/orders/stats/")
def order_statistics(db: Session = Depends(get_db)):
    stats = crud.count_orders_by_status(db)
    return {status.value: count for status, count in stats}
