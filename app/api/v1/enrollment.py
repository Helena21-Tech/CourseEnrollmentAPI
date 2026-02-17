from fastapi import APIRouter, status, Depends
from app.schemas.enrollment import EnrollmentCreate
from app.services.enrollment import EnrollmentService
from app.api.deps import is_user_admin, is_user_student

enrollment_router = APIRouter()

# Enroll a student in a course
@enrollment_router.post("/", status_code=status.HTTP_201_CREATED)
def enroll_student(enrollment_data: EnrollmentCreate, current_user: int = Depends(is_user_student) ):
    return EnrollmentService.enroll_student(enrollment_data)

# Deregister a student from a course
@enrollment_router.delete("/student/{student_user_id}/course/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def deregister_student(student_user_id: int, course_id: int, current_user: int = Depends(is_user_student)):
    return EnrollmentService.deregister_student(student_user_id, course_id)

# Retrieve enrollments for a specific student
@enrollment_router.get("/student/{student_user_id}")
def get_student_enrollments(student_user_id: int, current_user: int = Depends(is_user_student)):
    return EnrollmentService.get_student_enrollments(student_user_id)

# Retrieve all enrollments
@enrollment_router.get("/")
def get_all_enrollments(current_user: int = Depends(is_user_admin)):
    return EnrollmentService.get_all_enrollments()

# Retrieve enrollments for a specific course
@enrollment_router.get("/course/{course_id}")
def get_course_enrollments(course_id: int, current_user: int = Depends(is_user_admin)):
    return EnrollmentService.get_course_enrollments(course_id)

# Force deregister a student from a course (admin only)
@enrollment_router.delete("/course/{course_id}/student/{student_user_id}", status_code=status.HTTP_204_NO_CONTENT)
def force_deregister_student(course_id: int, student_user_id: int, current_user: int = Depends(is_user_admin)):
    return EnrollmentService.force_deregister_student(course_id, student_user_id)