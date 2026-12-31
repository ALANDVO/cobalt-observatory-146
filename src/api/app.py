from fastapi import FastAPI

app = FastAPI(
    title="cobalt-observatory-146",
    description="AI/ML developer tools for running and training LLMs and diffusion models locally",
    version="0.1.0",
)


@app.get("/api/health", tags=["health"])
async def health_check():
    """Return service health status."""
    return {"status": "ok", "version": "0.1.0"}


@app.get("/api/status", tags=["status"])
async def status_check():
    """Return detailed service status."""
    return {
        "status": "ok",
        "version": "0.1.0",
        "service": "cobalt-observatory-146",
        "features": ["health-check"],
    }
