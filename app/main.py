from fastapi import FastAPI

app= FastAPI(
	title="Devops Demo",
	description="Containerized Python API for CI/CD Demo",
	version="1.0.0"
)

@app.get("/")
def read_root():
	return {"message":"Welcome to the DevOps Python API"}

@app.get("/health")
def health_check():
	return {"status":"healthy", "service":"fastapi-ci"}


