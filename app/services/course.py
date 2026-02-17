from fastapi import HTTPException, status
from app.schemas.course import CourseCreate, Course
from app.core.db import courses_db

class CourseService:

    @staticmethod
    def create_course(course_create: CourseCreate):
        if not course_create.title.strip():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Title cannot be empty")
        if not course_create.code.strip():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Code cannot be empty")
        for course in courses_db.values():
            if course.code == course_create.code:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Course code must be unique")
        course_id = len(courses_db) + 1
        course = Course(id=course_id, title=course_create.title, code=course_create.code)
        courses_db[course_id] = course
        return course
    
    @staticmethod
    def get_courses():
        courses = list(courses_db.values())
        return courses
    
    @staticmethod
    def get_course(id: int):
        course = courses_db.get(id)
        if not course:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
        return course
    
    @staticmethod
    def update_course_fully(id:int, course_update: CourseCreate):
        course = courses_db.get(id)
        if not course:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
        if not course_update.title.strip():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Title cannot be empty")
        if not course_update.code.strip():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Code cannot be empty")
        for course in courses_db.values():
            if course.code == course_update.code and course.id != id:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Course code must be unique")
        updated_course = Course(id=id, title=course_update.title, code=course_update.code)
        courses_db[id] = updated_course
        return {"message": f"Course with id {id} updated successfully", "course": updated_course}

    @staticmethod
    def delete_course(id: int):
        course = courses_db.get(id)
        if not course:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
        del courses_db[id]
        return {"message": f"Course with id {id} deleted successfully"}