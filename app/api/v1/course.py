from fastapi import APIRouter, status, Depends
from app.schemas.course import CourseCreate, Course
from app.services.course import CourseService
from app.api.deps import is_user_admin

course_router = APIRouter()

# Retrieve all courses
@course_router.get("/")
def get_courses():
    return CourseService.get_courses()

#Retrieve a specific course by ID
@course_router.get("/{id}")
def get_course(id: int):
    return CourseService.get_course(id)

# Create a new course
@course_router.post("/", status_code=status.HTTP_201_CREATED)
def create_course(course_create: CourseCreate, current_user: int = Depends(is_user_admin)):
    return CourseService.create_course(course_create)

# Update fully an existing course by ID
@course_router.put("/{id}")
def update_course(id:int, course_update: CourseCreate, current_user: int = Depends(is_user_admin)):
    return CourseService.update_course_fully(id, course_update)

# Delete a course by ID
@course_router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(id: int, current_user: int = Depends(is_user_admin)):
    return CourseService.delete_course(id)