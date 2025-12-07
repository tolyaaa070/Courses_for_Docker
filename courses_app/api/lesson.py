from fastapi import Depends, HTTPException, APIRouter
from courses_app.db.models import Lesson
from courses_app.db.schema import LessonSchema ,LessonCreateSchema
from courses_app.db.database import SessionLocal
from typing import List
from sqlalchemy.orm import Session

lesson_router = APIRouter(prefix='/lesson' , tags=['Lesson'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@lesson_router.post('/', response_model=LessonSchema)
async def lesson_create(lesson : LessonCreateSchema,
                         db: Session= Depends(get_db)):
    db_lesson = Lesson(**lesson.dict())
    db.add(db_lesson)
    db.commit()
    db.refresh(db_lesson)
    return db_lesson

@lesson_router.get('/',response_model=List[LessonSchema])
async def lesson_list(db: Session = Depends(get_db)):
    return db.query(Lesson).all()


@lesson_router.get('/{lesson_id}',response_model =LessonSchema)
async def lesson_detail(lesson_id: int, db: Session = Depends(get_db)):
    db_lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()

    if db_lesson is None:
        raise HTTPException(status_code=404, detail = 'Not Found')
    return db_lesson

@lesson_router.put('/{lesson_id}', response_model=dict)
async def lesson_update(lesson : LessonCreateSchema,lesson_id: int,
                         db : Session = Depends(get_db)):
    db_lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not db_lesson:
        raise HTTPException(status_code=404, detail = ' Not Found')
    for lesson_key , lesson_value in lesson.dict().items():
        setattr(db_lesson , lesson_key,lesson_value)

        db.commit()
        db.refresh(db_lesson)

        return {'message':'Успешно!'}

@lesson_router.delete('/{lesson_id}',response_model =LessonSchema)
async def lesson_delete(lesson_id: int, db: Session = Depends(get_db)):
    db_lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()

    if db_lesson is None:
        raise HTTPException(status_code=404, detail = 'Not Found')
    db.delete(db_lesson)
    db.commit()
    return {'massage' : 'Удалено!'}



