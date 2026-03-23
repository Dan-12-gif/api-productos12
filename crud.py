from sqlalchemy.orm import Session
import models
import dtos

def get_productos(db: Session):
    return db.query(models.Producto).all()

def find_producto(db: Session, producto_id: int):
    return db.query(models.Producto).filter(models.Producto.id == producto_id).first()

def crear_producto(db: Session, producto: dtos.ProductoCreate):
    db_producto = models.Producto(nombre=producto.nombre, precio=producto.precio)
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)
    return db_producto

def actualizar_producto(db: Session, producto_id: int, producto_update: dtos.ProductoCreate): # Se corrigió db: Session
    db_producto = find_producto(db, producto_id)
    if db_producto:
        db_producto.nombre = producto_update.nombre
        db_producto.precio = producto_update.precio
        db.commit()
        db.refresh(db_producto)
    return db_producto

def eliminar_producto(db: Session, producto_id: int): # Se corrigió la coma por dos puntos
    db_producto = find_producto(db, producto_id)
    if db_producto:
        db.delete(db_producto)
        db.commit()
    return db_producto