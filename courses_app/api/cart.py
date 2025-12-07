from fastapi import Depends, HTTPException, APIRouter
from courses_app.db.models import Cart,CartItem,Course
from courses_app.db.schema import CartSchema,CartItemSchema,CartItemCreateSchema
from courses_app.db.database import SessionLocal
from typing import List
from sqlalchemy.orm import Session


cart_router = APIRouter(prefix='/cart' , tags=['Cart'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@cart_router.get('/' ,response_model=CartSchema)
async def cart_list(user_id : int ,
                     db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart:
        raise HTTPException(status_code=404 , detail='Корзина не найдена!')
    return cart

@cart_router.post('/',response_model=CartItemSchema)
async def cart_add(item_data : CartItemCreateSchema,user_id : int,
                   db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart :
        cart=  Cart(user_id = user_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)

    course = db.query(Course).filter(Course.id == item_data.course_id).first()
    if not course :
        raise HTTPException(status_code=404 , detail='Course ne naiden')

    product_item = db.query(CartItem).filter(CartItem.cart_id == cart.id,
                                             CartItem.course_id == item_data.course_id).first()

    if product_item:
        raise HTTPException(status_code=404 , detail='Product uzhe v korzine')

    course_item = CartItem(cart_id =cart.id, course_id = item_data.course_id)
    db.add(course_item)
    db.commit()
    db.refresh(course_item)

    return course_item


@cart_router.delete('/course_id')
async def cart_delete(course_id : int , user_id : int,
                      db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()

    if not cart:
        raise HTTPException(status_code=404, detail='korzina ne naidena!')

    cart_item = db.query(CartItem).filter(CartItem.cart_id == cart.id,
                                          CartItem.course_id == course_id).first()
    if not cart_item:
        raise  HTTPException(status_code=404 , detail='Product otsutsvuet v korzine')

    db.delete(cart_item)
    db.commit()
    return {'message' : 'udaleno'}