from fastapi import FastAPI
from routes import ask, upload


app = FastAPI()

app.include_router(ask.router, prefix="/api")
app.include_router(upload.router, prefix="/api") 


@app.get("/")
def root():
    return {"message": "API is running"}