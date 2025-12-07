from fastapi import FastAPI
from fastapi.response import JSONResponse
from app.routers import creatives,campaigns

app = FastAPI()

app.include_router(campaigns.router)
app.include_router(creatives.router)

@app.get("/")
def health():
    return JSONResponse(status_code=200)