from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from src.dynamodb import get_all_users, create_user
from s3 import upload_file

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

# POST /users
@app.post("/users")
def create_user_endpoint(
    name: str = Form(...),
    email: str = Form(...),
    avatar: UploadFile = File(...)
):
    try:
        avatar_url = upload_file(avatar)

        user = {
            "name": name,
            "email": email,
            "avatar_url": avatar_url
        }

        create_user(user)

        return user

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
