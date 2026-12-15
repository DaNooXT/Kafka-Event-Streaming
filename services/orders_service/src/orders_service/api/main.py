from fastapi import FastAPI

app = FastAPI(
    title="Orders Service",
    description="Microservice responsible for managing products, sellers and orders.",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "service": "orders-service",
    }
