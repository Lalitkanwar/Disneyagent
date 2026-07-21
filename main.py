import sys
import os

# Prevent standard Python imports of google._upb (compiled C extension) to bypass custom tp_new TypeError in Python 3.14
sys.modules['google._upb'] = None
sys.modules['google._upb._message'] = None
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"

from dotenv import load_dotenv

# Load env variables before any other imports so they are available globally
load_dotenv()

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from api.middleware.auth_middleware import AuthMiddleware
from api.routes.auth import router as auth_router
from api.routes.chat import router as chat_router
from api.routes.history import router as history_router
from api.routes.characters import router as characters_router
from api.routes.memory import router as memory_router
from api.routes.embeddings import router as embeddings_router
from api.routes.compat import router as compat_router
from utils.logger import get_logger

logger = get_logger("main")

# Initialize Rate Limiter
# Rate limit per user (or fallback to remote address if user is unauthenticated)
def get_user_or_ip_limit_key(request: Request) -> str:
    user_payload = getattr(request.state, "user", None)
    if user_payload and isinstance(user_payload, dict):
        user_id = user_payload.get("id")
        if user_id:
            return user_id
    return get_remote_address(request)

limiter = Limiter(key_func=get_user_or_ip_limit_key, default_limits=["20/minute"])

# Initialize FastAPI App
app = FastAPI(
    title="Disney AI Character Chatbot Platform",
    description="Production-ready FastAPI backend featuring 5 legendary Disney personalities.",
    version="1.0.0"
)

# Attach Limiter to app state & add exception handler
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS Setup
origins_env = os.getenv("CORS_ORIGINS", "http://localhost:3000")
origins = [origin.strip() for origin in origins_env.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# JWT Auth Middleware
app.add_middleware(AuthMiddleware)

# Register Routes
app.include_router(auth_router, tags=["auth"])
app.include_router(chat_router, prefix="/chat", tags=["chat"])
app.include_router(history_router, prefix="/history", tags=["history"])
app.include_router(characters_router, prefix="/characters", tags=["characters"])
app.include_router(memory_router, prefix="/memory", tags=["memory"])
app.include_router(embeddings_router, prefix="/embedding", tags=["embeddings"])
app.include_router(compat_router, tags=["compatibility"])

@app.get("/health", tags=["health"])
@limiter.exempt  # Health checks should be exempt from rate limiting
async def health_check():
    """Simple API status checks."""
    return {
        "status": "healthy",
        "environment": os.getenv("ENVIRONMENT", "development")
    }

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting uvicorn server...")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
