from fastapi import FastAPI
import uvicorn
from courses_app.api import category, lesson,course,reviews,auth,social_auth ,cart,favorite
from starlette.middleware.sessions import SessionMiddleware
from courses_app.admin.setup import setup_admin

course_app = FastAPI()
course_app.include_router(category.category_router)
course_app.include_router(lesson.lesson_router)
course_app.include_router(course.course_router)
course_app.include_router(reviews.reviews_router)
course_app.include_router(auth.auth_router)
course_app.include_router(cart.cart_router)
course_app.include_router(favorite.favorite_router)
course_app.include_router(social_auth.social_router)
course_app.add_middleware(SessionMiddleware, secret_key='SECRET_KEY')
setup_admin(course_app)




if __name__ == '__main__':
    uvicorn.run(course_app ,host='127.0.0.1' , port=8000)