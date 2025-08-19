from fastapi import HTTPException, status
from app.models.auth_model import LoginRequest, User, UserDocument
from app.utils.hash import hash_password, verify_password
from app.utils.jwt import create_access_token

async def signup_user(user: User):
        
        
        existing_user = UserDocument.objects(email=user.email).first()
        if existing_user:
            raise HTTPException(status_code=400,detail="User already exists")
        
        
        hashed_pw = hash_password(user.password)
        
       
        new_user = UserDocument(
            name=user.name,
            email=user.email,
            password=hashed_pw
        )
        new_user.save()
        
        
        return {"message": "User created successfully", "user": {
            "id": str(new_user.id),
            "name": new_user.name,
            "email": new_user.email
        }}
        

# Login user function 
async def login_user(payload: LoginRequest):
    user = UserDocument.objects(email=payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid credentials")
    
    
    
    if not verify_password(payload.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid credentials")
    
    
    
    token = create_access_token({"sub": str(user.id)})
    
    
    return {"access_token": token, "token_type": "bearer"}