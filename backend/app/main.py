from fastapi import FastAPI
from starlette.responses import JSONResponse

from app.api import auth

app = FastAPI(title="DarkTower API")

app.include_router(auth.router)

@app.get("/", tags=["health"])
async def health():
    return 'ok'
