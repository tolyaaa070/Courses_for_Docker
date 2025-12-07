from .models import STATUS_CHOICES , TYPE_CHOICES
from pydantic import BaseModel , EmailStr
from typing import Optional , List
from datetime import datetime

class UserProfileSchema(BaseModel):
    id: int
    first_name : str
    last_name : str
    username : str
    email : EmailStr
    age : Optional[int]
    phone_number : Optional[str]
    profile_picture : Optional[str]
    password : str

    class Config:
        from_attributes = True

class UserProfileLoginSchema(BaseModel):
    username : str
    password : str

    class Config:
        from_attributes = True

class UserProfileCreateSchema(BaseModel):
    first_name : str
    last_name : str
    username : str
    email : EmailStr
    age : Optional[int]
    phone_number : Optional[str]
    profile_picture : Optional[str]
    password : str

    class Config:
        from_attributes = True

class CategorySchema(BaseModel):
    id : int
    category_name : str

    class Config:
        from_attributes = True

class CategoryCreateSchema(BaseModel):
    category_name : str

    class Config:
        from_attributes = True

class CoursesSchema(BaseModel):
    id: int
    course_name : str
    description : str
    category_id : int
    author_id : int
    level : STATUS_CHOICES
    price : float
    type_course : TYPE_CHOICES
    created_at : datetime
    course_certificate : bool

    class Config:
        from_attributes = True

class LessonSchema(BaseModel):
    id : int
    title : str
    video_url : str
    video : str
    content : str
    course_id : int

    class Config:
        from_attributes = True


class LessonCreateSchema(BaseModel):
    title : str
    video_url : str
    video : str
    content : str
    course_id : int

    class Config:
        from_attributes = True

class ReviewsSchema(BaseModel):
    id : int
    course_id : int
    user_id : int
    text : str
    stars : int


    class Config:
        from_attributes = True
class ReviewsCreateSchema(BaseModel):
    id : int
    course_id : int
    user_id : int
    text : str
    stars : int


    class Config:
        from_attributes = True

class CartItemSchema(BaseModel):
    course_id : int
    quantity : int


    class Config:
        from_attributes = True


class CartSchema(BaseModel):
    id : int
    user_id : int
    cart_item :  List[CartItemSchema] = []

    class Config:
        from_attributes = True

class CartItemCreateSchema(BaseModel):
    course_id : int


    class Config:
        from_attributes = True

class FavoriteItemSchema(BaseModel):
    course_id : int
    quantity : int


    class Config:
        from_attributes = True


class FavoriteSchema(BaseModel):
    id : int
    user_id : int
    favorite_item : List[FavoriteItemSchema] = []


    class Config:
        from_attributes = True
class FavoriteItemCreateSchema(BaseModel):
    course_id: int

    class Config:
        from_attributes = True

