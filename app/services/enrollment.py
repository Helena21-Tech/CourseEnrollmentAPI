from fastapi import HTTPException, status
from app.core.db import enrollments_db, users_db, courses_db
from app.schemas.enrollment import EnrollmentCreate, Enrollment


class EnrollmentService:

    @staticmethod
    def enroll_student(enrollment_data: EnrollmentCreate ):
        if not enrollment_data.user_id in users_db:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        if not enrollment_data.course_id in courses_db:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
        for enrollment in enrollments_db.values():
            if enrollment.course_id == enrollment_data.course_id and enrollment.user_id == enrollment_data.user_id:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Student is already enrolled in this course")
        enrollment_id = len(enrollments_db) + 1
        enrollment = Enrollment(id=enrollment_id, user_id=enrollment_data.user_id, course_id=enrollment_data.course_id)
        enrollments_db[enrollment_id] = enrollment
        return {"message": "Student enrolled successfully", "enrollment": enrollment}
    
    @staticmethod
    def deregister_student(student_user_id: int, course_id: int):
        for key,enrollment in list(enrollments_db.items()):
            if enrollment.course_id == course_id and enrollment.user_id == student_user_id:
                del enrollments_db[key]
                return {"message": f"Student with id {student_user_id} deregistered from course with id {course_id} successfully"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Enrollment not found")
    
    @staticmethod
    def get_student_enrollments(student_user_id: int):
        if not student_user_id in users_db:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        student_enrollments = []
        for enrollment in enrollments_db.values():
            if enrollment.user_id == student_user_id:
                student_enrollments.append(enrollment)
        if not student_enrollments:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No enrollments found for this student")
        return {"enrollments": student_enrollments}
    
    @staticmethod
    def get_all_enrollments():
        enrollments = list(enrollments_db.values())
        if not enrollments:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No enrollments found")
        return {"enrollments": enrollments}
    
    @staticmethod
    def get_course_enrollments(course_id:int):
        if not course_id in courses_db:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
        course_enrollments = []
        for enrollment in enrollments_db.values():
            if enrollment.course_id == course_id:
                course_enrollments.append(enrollment)
        if not course_enrollments:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No enrollments found for this course")
        return {"enrollments": course_enrollments}
    
    @staticmethod
    def force_deregister_student(course_id: int, student_user_id: int):
        for key, enrollment in list(enrollments_db.items()):
            if enrollment.course_id == course_id and enrollment.user_id == student_user_id:
                del enrollments_db[key]
                return {"message": f"Student with id {student_user_id} force deregistered from course with id {course_id} successfully"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Enrollment not found")