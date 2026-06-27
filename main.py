from fastapi import FastAPI
from routes.playground import router

app = FastAPI()

app.include_router(router)


@app.get("/")
async def get_server_status():
    return {"message": "Server Running!"}
