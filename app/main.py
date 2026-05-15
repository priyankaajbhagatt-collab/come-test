"""FastAPI entrypoint for come-test."""
from fastapi import FastAPI

app = FastAPI(title="come-test")


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/")
async def root() -> dict[str, str]:
    return {
        "service": "come-test",
        "description": "come-test",
        "product": "cart",
        "domain": "cart",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=3000, reload=False)
