from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import health, preprocess, summarize

app = FastAPI(title="Extractive Text Summarizer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api", tags=["health"])
app.include_router(preprocess.router, prefix="/api", tags=["preprocess"])
app.include_router(summarize.router, prefix="/api", tags=["summarize"])
