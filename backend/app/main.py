from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.upload import router as upload_router
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="AuditFlow")

# CORS CONFIG
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount(
    "/reports",
    StaticFiles(directory="app/storage/reports"),
    name="reports",
)

# ROUTES
app.include_router(upload_router)

@app.get("/")
def home():
    return {
        "message": "AuditFlow API Running"
    }