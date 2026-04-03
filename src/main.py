import uuid
from fastapi import FastAPI, UploadFile, File, Form, HTTPException, status
from src.dynamodb import get_all_users, create_user, get_user_by_email
from src.s3 import upload_file

app = FastAPI()

# Health check
@app.get("/health")
def health():
    return {"status": "ok"}

# GET /users
@app.get("/users")
def get_users():
    try:
        return get_all_users()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# GET /users/{email}
@app.get("/users/{email}")
def get_user(email: str):
    user = get_user_by_email(email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# POST /users
@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user_endpoint(
    name: str = Form(...),
    email: str = Form(...),
    avatar: UploadFile = File(...)
):
    try:
        avatar_url = upload_file(avatar)

        user = {
            "id": str(uuid.uuid4()),
            "name": name,
            "email": email,
            "avatar_url": avatar_url
        }

        create_user(user)
        return user

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
