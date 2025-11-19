from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.v1 import router as api_v1_router

app = FastAPI(title="CRM后台")
app.include_router(api_v1_router, prefix="/api/v1")
app.mount("/files", StaticFiles(directory="app/uploads"), name="files")