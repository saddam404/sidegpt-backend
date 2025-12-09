from fastapi import FastAPI

from routers.basic_routes import router as basic_router
from routers.telegram_routes import router as telegram_router


app = FastAPI(
    title="AgenticAI Backend",
    description="Backend API for AI automation, Telegram integration, PDF reports, Google Sheets, etc.",
    version="1.0.0"
)

# Include route groups
app.include_router(basic_router)

# Default route
@app.get("/")
def root():
    return {"message": "AgenticAI backend is running!"}
