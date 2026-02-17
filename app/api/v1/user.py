from fastapi import APIRouter, status
from app.schemas.user import UserCreate, User
from app.services.user import UserService

user_router = APIRouter()

# create a user
@user_router.post("/", status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    return UserService.create_user(user)
    
# Retrieve all users
@user_router.get("/")
def get_users():
    return UserService.get_users()
  
# Retrieve a user by id
@user_router.get("/{id}")
def get_user(id: int):
    return UserService.get_user(id)
   