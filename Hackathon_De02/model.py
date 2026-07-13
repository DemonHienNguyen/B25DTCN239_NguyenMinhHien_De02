from database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Float

class CourseModel(Base):
    __tablename__ = "courses"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    course_name: Mapped[str] = mapped_column(String(255), nullable=False)
    category: Mapped[str] = mapped_column(String(155), nullable=False)
    instructor_name: Mapped[str] = mapped_column(String(255), nullable=False)
    tuition_fee: Mapped[float] = mapped_column(Float, nullable=False)