from .views import *
from fastapi import FastAPI
from sqladmin import Admin
from courses_app.db.database import engine

def setup_admin(course_app:FastAPI):
    admin = Admin(course_app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(CategoryAdmin)
    admin.add_view(LessonAdmin)
    admin.add_view(ReviewsAdmin)
    admin.add_view(CourseAdmin)

