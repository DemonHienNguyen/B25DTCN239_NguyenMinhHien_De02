from sqlalchemy.orm import Session
from model import CourseModel 
from schema import InputRequest, UpdateRequest

def get_all(db: Session):
    return db.query(CourseModel).all() 

def search(db: Session, category: str):
    return db.query(CourseModel).filter(CourseModel.category == category)

def post_course(db: Session, new_course: InputRequest):
    new_data = CourseModel(
        course_name = new_course.course_name,
        category = new_course.category,
        instructor_name = new_course.instructor_name,
        tuition_fee = new_course.tuition_fee
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return new_data

def get_detail(db: Session, id: int):
    return db.query(CourseModel).filter(CourseModel.id == id).first()

def put_course(db:Session, id:int, update_course: UpdateRequest):
    the_update_course = get_detail(db, id)
    if the_update_course is None:
        return None 
    for key, value in update_course.model_dump(exclude_unset=True).items():
        setattr(the_update_course, key, value)
        
    db.commit()
    db.refresh(the_update_course)
    return the_update_course

def delete(db: Session, course_id: int):
    the_delete_course = get_detail(db, course_id)
    if the_delete_course is None:
        return None 
    db.delete(the_delete_course)
    db.commit()
    return True 