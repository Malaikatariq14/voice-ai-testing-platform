from fastapi import FastAPI

app = FastAPI(title="Voice AI Testing Platform")


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Voice AI Testing Platform backend is running"
    }