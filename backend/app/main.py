from fastapi import FastAPI

app = FastAPI(
	title="Enterprise AI Workflow Platform",
	version="0.1.0",
	description="A multi-tenant platform for workflow automation and governed AI services.",
)


@app.get("/health", tags=["System"])
def health_check() -> dict[str, str]:
	return {"status": "healthy"}
