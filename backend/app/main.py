from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.rag_routes import router as rag_router

app = FastAPI(
    title="RAG Management API"
)

# =====================================
# CORS
# =====================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================
# ROUTES
# =====================================

app.include_router(
    rag_router,
    prefix="/api",
    tags=["RAG"]
)

@app.get("/")
def health():

    return {
        "status": "success",
        "message": "RAG API Running"
    }