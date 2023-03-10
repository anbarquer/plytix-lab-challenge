import uvicorn
from fastapi import FastAPI
from product_service.api.v1.product import router


app = FastAPI()

app.include_router(router)


@app.on_event("startup")
async def startup_event():
    ...


@app.get("/health")
async def health_check():
    return "OK"


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=5000)
