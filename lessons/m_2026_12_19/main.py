from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World!!!!!"}

# uvicorn lessons.m_2026_12_19.main:app --reload
