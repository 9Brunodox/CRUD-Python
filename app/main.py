from fastapi import FastAPI

from app.api.user_routes import router as user_router

app = FastAPI(title="CRUD Users API")
app.include_router(user_router)
