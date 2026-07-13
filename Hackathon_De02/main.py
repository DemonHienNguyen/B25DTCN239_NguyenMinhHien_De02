from fastapi import FastAPI, status, HTTPException, Query
from database import Base, data_base, engine 
from model import CourseModel
from service import get_all, search, post_course, get_detail, put_course, delete
from respond import StandartRespond
from schema import OutputCourse, InputRequest, UpdateRequest
from exception import handler_exception
app = FastAPI()

Base.metadata.create_all(bind=engine)

handler_exception(app)


@app.get("/")
def home() -> dict[str , str | None ]:
    return {
        "message": "API đang chạy",
        "data": None
    }
@app.get("/course/{course_id}",  response_model= StandartRespond[OutputCourse], status_code=status.HTTP_200_OK)
def get_detail_course(db: data_base, course_id: int):
    the_detail_course = get_detail(db, course_id)
    if the_detail_course is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách phù hợp"
        )
    return StandartRespond(
        status_code=status.HTTP_200_OK,
        error=None,
        message="Khóa học chi tiết",
        data=get_detail(db, course_id)
    )

@app.get("/course", response_model= StandartRespond[list[OutputCourse]], status_code=status.HTTP_200_OK)
def get_all_course(db: data_base):
    return StandartRespond(
        status_code=status.HTTP_200_OK,
        error=None,
        message="Danh sách các khóa học",
        data=get_all(db)
    )

@app.get("/course/search", response_model= StandartRespond[list[OutputCourse]], status_code=status.HTTP_200_OK)
def search_course(db: data_base, category: str =  Query(None)):
    return StandartRespond(
        status_code=status.HTTP_200_OK,
        error=None,
        message="Danh sách các khóa học  đã được lọc",
        data=search(db, category)
    )

@app.post("/course", response_model= StandartRespond[OutputCourse], status_code=status.HTTP_201_CREATED)
def create_new_course(db: data_base, new_course: InputRequest):
    return StandartRespond(
        status_code=status.HTTP_201_CREATED,
        error=None,
        message="Thêm thành công khóa học",
        data=post_course(db, new_course)
    )
    
@app.put("/course/{course_id}",  response_model= StandartRespond[OutputCourse], status_code=status.HTTP_200_OK)
def update_course(db: data_base, course_id: int, update_course: UpdateRequest):
    check = put_course(db, course_id, update_course)
    if check is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách phù hợp"
        )
    return StandartRespond(
        status_code=status.HTTP_200_OK,
        error=None,
        message="Cập nhật thành công khóa học",
        data=check
    )
    
@app.delete("/course/{course_id}",  response_model= StandartRespond[None], status_code=status.HTTP_200_OK)
def delete_course(db:data_base, course_id: int):
    check = delete(db, course_id)
    if check is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách phù hợp"
        )
    return StandartRespond(
        status_code=status.HTTP_200_OK,
        error=None,
        message="Xóa khóa học thành công",
        data=None
    )