from pydantic import BaseModel, Field, ConfigDict

class CourseBase(BaseModel):
    course_name: str | None = Field(default=None, min_length=1)
    category: str | None = Field(default=None, min_length=1)
    instructor_name: str | None = Field(default=None, min_length=1) 
    tuition_fee: float | None = Field(default=None, gt=0)
    
class InputRequest(CourseBase):
    pass

class UpdateRequest(CourseBase):
    pass

class OutputCourse(CourseBase):
    id: int 
    
    model_config = ConfigDict(
        from_attributes=True,
    )