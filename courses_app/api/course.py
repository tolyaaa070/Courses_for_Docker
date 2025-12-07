from fastapi import Depends, HTTPException, APIRouter
from courses_app.db.models import Course
from courses_app.db.schema import CoursesSchema
from courses_app.db.database import SessionLocal
from typing import List
from sqlalchemy.orm import Session

course_router = APIRouter(prefix='/course' , tags=['Course'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@course_router.post('/', response_model=CoursesSchema)
async def course_create(course : CoursesSchema,
                         db: Session= Depends(get_db)):
    db_course = Course(**course.dict())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

@course_router.get('/',response_model=List[CoursesSchema])
async def course_list(db: Session = Depends(get_db)):
    return db.query(Course).all()


@course_router.get('/{course_id}',response_model =CoursesSchema)
async def course_detail(course_id: int, db: Session = Depends(get_db)):
    db_course = db.query(Course).filter(Course.id == course_id).first()

    if db_course is None:
        raise HTTPException(status_code=404, detail = 'Not Found')
    return course_id

@course_router.put('/{course_id}', response_model=dict)
async def course_update(course : CoursesSchema,course_id: int,
                         db : Session = Depends(get_db)):
    db_course = db.query(Course).filter(Course.id == course_id).first()
    if not db_course:
        raise HTTPException(status_code=404, detail = ' Not Found')
    for course_key , course_value in course.dict().items():
        setattr(db_course , course_key,course_value)

        db.commit()
        db.refresh(db_course)

        return {'message':'Успешно!'}

@course_router.delete('/{course_id}',response_model =CoursesSchema)
async def courses_delete(course_id: int, db: Session = Depends(get_db)):
    db_course = db.query(Course).filter(Course.id == course_id).first()

    if db_course is None:
        raise HTTPException(status_code=404, detail = 'Not Found')
    db.delete(db_course)
    db.commit()
    return {'massage' : 'Удалено!'}



