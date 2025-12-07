from .database import Base
from sqlalchemy import ForeignKey,String,Integer ,DateTime,Enum , Text, Boolean, DECIMAL
from sqlalchemy.orm import Mapped, mapped_column,relationship
from datetime import datetime
from typing import  Optional,List
from enum import Enum as PyEnum

class UserProfile(Base):
    __tablename__ = 'userprofile'

    id : Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    first_name : Mapped[str] = mapped_column(String(32))
    last_name : Mapped[str]= mapped_column(String(32))
    username : Mapped[str] = mapped_column(String,nullable=True, unique=True)
    email : Mapped[str] = mapped_column(String, unique=True)
    age : Mapped[Optional[int]] = mapped_column(Integer,nullable=True)
    phone_number : Mapped[Optional[str]] = mapped_column(String , nullable=True)
    profile_picture : Mapped[Optional[str]] = mapped_column(String,nullable=True)
    password : Mapped[str] = mapped_column(String, nullable=False)
    author_courses : Mapped[List['Course']] = relationship('Course' , back_populates='author',
                                                     cascade='all , delete-orphan')
    author_reviews : Mapped[List['CourseReview']] = relationship('CourseReview' , back_populates='user',
                                                                 cascade='all , delete-orphan')
    user: Mapped[List['RefreshToken']] = relationship('RefreshToken' , back_populates='user',
                                                                 cascade='all , delete-orphan')
    cart_user : Mapped['Cart'] = relationship('Cart', back_populates='user',
                                              cascade='all , delete-orphan', uselist=False)
    favorite_user : Mapped['Favorite'] = relationship('Favorite' , back_populates='user',
                                                      cascade='all , delete-orphan',uselist=False)
    def __repr__(self):
        return f'{self.first_name}, {self.last_name}'

class RefreshToken(Base):
    __tablename__= 'refresh_token'

    id : Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id : Mapped[int] = mapped_column(ForeignKey('userprofile.id'))
    user : Mapped[UserProfile] = relationship(UserProfile , back_populates='user')
    token : Mapped[str] = mapped_column(String , nullable=False)
    create_date : Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)

class Category(Base):
    __tablename__ = 'category'

    id : Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    category_name : Mapped[str] = mapped_column(String(32))
    category_courses : Mapped[List['Course']] = relationship('Course' , back_populates='category',
                                                             cascade='all , delete-orphan')
    def __repr__(self):
        return f'{self.category_name}'
class STATUS_CHOICES(str,PyEnum):
    легкий ='легкий'
    средний ='средний'
    сложный ='сложный'

class TYPE_CHOICES(str,PyEnum):
    бесплатный='бесплатный'
    платный='платный'


class Course(Base):
    __tablename__ = 'course'


    id : Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    course_name : Mapped[str] = mapped_column(String)
    description : Mapped[str] = mapped_column(Text)
    category_id : Mapped[int]= mapped_column(ForeignKey('category.id'))
    category : Mapped[Category] = relationship(Category , back_populates='category_courses')
    author_id : Mapped[int] = mapped_column(ForeignKey('userprofile.id'))
    author : Mapped[UserProfile] = relationship(UserProfile,back_populates='author_courses')
    level : Mapped[STATUS_CHOICES] = mapped_column(Enum(STATUS_CHOICES))
    price : Mapped[float] = mapped_column(DECIMAL(10, 2))
    type_course : Mapped[TYPE_CHOICES] = mapped_column(Enum(TYPE_CHOICES), default=TYPE_CHOICES.платный)
    created_at : Mapped[datetime] = mapped_column(DateTime , default=datetime.utcnow)
    course_certificate : Mapped[bool] = mapped_column(Boolean , default=True)
    course_reviews : Mapped[List['CourseReview']] = relationship('CourseReview' , back_populates='course',
                                                                 cascade='all , delete-orphan')
    lesson : Mapped[List['Lesson']] = relationship('Lesson' , back_populates='course',
                                                   cascade='all , delete-orphan')
    cart_item : Mapped[List['CartItem']] = relationship('CartItem' , back_populates='course',
                                                        cascade='all , delete-orphan')
    def __repr__(self):
        return f'{self.course_name},{self.author}'

class Lesson(Base):
    __tablename__ = 'lesson'

    id : Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    title : Mapped[str] = mapped_column(String)
    video_url : Mapped[str] = mapped_column(String)
    video : Mapped[str] = mapped_column(String)
    content : Mapped[str] = mapped_column(String)
    course_id : Mapped[int] = mapped_column(ForeignKey('course.id'))
    course : Mapped[Course] = relationship(Course,back_populates='lesson')
    def __repr__(self):
        return f'{self.title},{self.course}'

class CourseReview(Base):
    __tablename__ = 'review'


    id : Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    course_id : Mapped[int] = mapped_column(ForeignKey('course.id'))
    course : Mapped[Course] = relationship(Course , back_populates='course_reviews')
    user_id : Mapped[int] = mapped_column(ForeignKey('userprofile.id'))
    user : Mapped[UserProfile] = relationship(UserProfile , back_populates='author_reviews')
    text :  Mapped[str] = mapped_column(Text)
    stars : Mapped[int] = mapped_column(Integer)

    def __repr__(self):
        return f'{self.course} , {self.user}'

class Cart(Base):
    __tablename__= 'cart'

    id : Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id : Mapped[int] = mapped_column(ForeignKey('userprofile.id'), unique=True)
    user: Mapped[UserProfile] = relationship(UserProfile , back_populates='cart_user')
    cart_item : Mapped[List['CartItem']] = relationship('CartItem' , back_populates='cart',
                                                        cascade='all , delete-orphan')


class CartItem(Base):
    __tablename__ = 'cart_item'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    cart_id : Mapped[int] = mapped_column(ForeignKey('cart.id'))
    cart : Mapped[Cart] = relationship(Cart ,back_populates='cart_item' )
    course_id : Mapped[int] = mapped_column(ForeignKey('course.id'))
    course : Mapped[Course] = relationship(Course, back_populates='cart_item' )
    quantity : Mapped[int] = mapped_column(Integer , default=1)

class Favorite(Base):
    __tablename__= 'favorite'

    id : Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id : Mapped[int] = mapped_column(ForeignKey('userprofile.id'), unique=True)
    user: Mapped[UserProfile] = relationship(UserProfile , back_populates='favorite_user')
    favorite_item : Mapped[List['FavoriteItem']] = relationship('FavoriteItem' , back_populates='favorite',
                                                                cascade='all , delete-orphan')


class FavoriteItem(Base):
    __tablename__ = 'favorite_item'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    favorite_id : Mapped[int] = mapped_column(ForeignKey('favorite.id'))
    favorite : Mapped[Favorite] = relationship(Favorite ,back_populates='favorite_item' )
    course_id : Mapped[int] = mapped_column(ForeignKey('course.id'))
    course : Mapped[Course] = relationship(Course  )
    quantity : Mapped[int] = mapped_column(Integer , default=1)