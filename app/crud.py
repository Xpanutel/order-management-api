from sqlalchemy.orm import Session
from . import models, schemas
from sqlalchemy import func
from typing import List, Optional
from datetime import datetime

def create_order(db: Session, order: schemas.OrderCreate):
    db_order = models.Order(**order.dict())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def get_orders(
    db: Session,
    client: Optional[str] = None,
    status: Optional[models.StatusEnum] = None,
    date_from: Optional[datetime] = None,
    date_to: Optional[datetime] = None
):
    query = db.query(models.Order)
    if client:
        query = query.filter(models.Order.client.ilike(f"%{client}%"))
    if status:
        query = query.filter(models.Order.status == status)
    if date_from:
        query = query.filter(models.Order.created_at >= date_from)
    if date_to:
        query = query.filter(models.Order.created_at <= date_to)
    return query.all()

def update_order_status(db: Session, order_id: int, status: models.StatusEnum):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if order:
        order.status = status
        db.commit()
        db.refresh(order)
    return order

def delete_order(db: Session, order_id: int):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if order:
        db.delete(order)
        db.commit()
    return order

def count_orders_by_status(db: Session):
    return db.query(models.Order.status, func.count(models.Order.id)).group_by(models.Order.status).all()
