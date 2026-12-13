A containerized Python web API built with FastAPI, featuring automated unit testing (`pytest`) and a Continuous Integration (CI) pipeline using Docker and GitHub Actions.

**Good for beginners**

**The structure is as follows**:
```
devops-fastapi-ci/ 
├── .github/
│ └── workflows/
│     └── ci.yml 
├── .gitignore 
├── .dockerignore 
├── Dockerfile 
├── app/ 
│ ├── __init__.py 
│ └── main.py
├── tests/
│ ├── __init__.py 
│ └── test_main.py 
└── requirements.txt
```

### Components:
- **.github/**: This is the folder that contains YAML file for GitHub Actions
- **Dockerfile:** File for Docker Image and spin up as well as containerisation
- **requirements.txt:** Has all the requirements necessary
- **app/**: Has the dummy or toy API with health endpoint for pytest and Docker to keep a health check on the API by pinging */health*
- **tests/**: Has the TestClient for client simulation to run the tests locally and in GitHub Actions
### Run Locally 
```bash
 pip install -r requirements.txt 
 pytest
```
### Run with Docker:
```bash
docker build -t devops-fastapi:v1 . 
docker run -p 8000:8000 devops-fastapi:v1
```
