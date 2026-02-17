from fastapi import HTTPException, status
from app.schemas.user import UserCreate, User
from app.core.db import users_db

class UserService:
    
    @staticmethod
    def create_user(user_create: UserCreate):
        if not user_create.name.strip():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Name cannot be empty")
        if not "@" in user_create.email or not user_create.email.endswith(".com") :
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email must be a valid email address")
        # for user in users_db.values():
        #     if user.email == user_create.email:
        #         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email must be unique")
        #     if user.name == user_create.name:
        #         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Name must be unique")
        user_id = len(users_db) + 1
        user = User(id= user_id, name = user_create.name, email = user_create.email, role = user_create.role)
        users_db[user_id] = user
       
        return user
    
    @staticmethod
    def get_users():
        users = list(users_db.values())
        return users

    @staticmethod
    def get_user(id: int):
        user = users_db.get(id)
        if not user:
             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return user
       