from sqladmin import ModelView
from courses_app.db.models import UserProfile,Course,CourseReview,Lesson,Category
class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]

class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.id , Category.category_name]

class CourseAdmin(ModelView , model= Course):
    column_list = [Course.course_name, Course.author, Course.id]

class ReviewsAdmin(ModelView , model = CourseReview):
    column_list = [CourseReview.course, CourseReview.user ]

class LessonAdmin(ModelView, model = Lesson):
    column_list = [Lesson.title , Lesson.course]