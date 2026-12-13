from fastapi import FastAPI

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy", "application": "GH600 Agentic AI Lab"}


@app.get("/version")
def version() -> dict[str, str]:
    return {"application": "GH600 Agentic AI Lab", "version": "1.0"}
