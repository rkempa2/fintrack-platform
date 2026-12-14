# fintrack-platform
Cloud-native financial transaction management platform demonstrating full-stack development, automated testing, containerization, and CI/CD.

# FinTrack Platform

FinTrack is a financial transaction management platform designed to demonstrate full-stack software development, API design, automated testing, and DevOps practices.

The project focuses on building a maintainable financial application with scalable architecture, reusable components, and integrated quality engineering practices.

## Project Status

🚧 Currently in development — Backend Foundation

## Technology Stack

| Component | Technology | Status |
|---|---|---|
| Backend | Python, FastAPI | Implemented |
| API Documentation | Swagger / OpenAPI | Implemented |
| Backend Testing | pytest, HTTPX | Planned |
| Frontend | React, TypeScript | Planned |
| Database | PostgreSQL, SQLAlchemy | Planned |
| End-to-End Testing | Playwright | Planned |
| Containerization | Docker | Planned |
| CI/CD | GitHub Actions | Planned |
| Orchestration | Kubernetes | Planned |

## Current Features

- FastAPI backend application
- REST API endpoints
- Application health check
- Interactive Swagger API documentation
- Isolated Python virtual environment

## Getting Started

### Prerequisites

- Python 3.12 (recommended)
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/rkempa2/fintrack-platform.git
cd fintrack-platform
```

### 2. Navigate to the Backend

```bash
cd backend
```

### 3. Create a Virtual Environment

For first-time setup:

```bash
python3.12 -m venv .venv
```

### 4. Activate the Virtual Environment

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 6. Verify the Python Environment

```bash
python --version
```

On macOS/Linux:

```bash
pwd
echo $VIRTUAL_ENV
which python
```

The active virtual environment should be located in:

```text
fintrack-platform/backend/.venv
```

## Running the Application

From the backend directory, with the virtual environment activated:

```bash
python -m uvicorn app.main:app --reload
```

The application will be available at:

http://127.0.0.1:8000

The `--reload` flag automatically restarts the application when source code changes are detected.

### API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description | Expected Status |
|---|---|---|---|
| GET | `/` | Application welcome message | 200 |
| GET | `/health` | Application health check | 200 |

### Example Health Check

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{
  "status": "healthy"
}
```

## Stopping the Application

Press `Ctrl + C` in the terminal running Uvicorn.

To deactivate the virtual environment:

```bash
deactivate
```

## Troubleshooting

### Address Already in Use (Errno 48)

This error occurs when Uvicorn cannot bind to the requested port.

On macOS, check for listening processes:

```bash
lsof -nP -iTCP:8000 -sTCP:LISTEN
```

Stop any previously running Uvicorn server using `Ctrl + C` in its terminal.

Alternatively, start the application on another port:

```bash
python -m uvicorn app.main:app --reload --port 8001
```

Access Swagger at:

http://127.0.0.1:8001/docs

### ModuleNotFoundError: No module named 'app'

Verify that the current working directory is `backend` and that the correct virtual environment is active.

From the repository root:

```bash
cd backend
source .venv/bin/activate
python -m uvicorn app.main:app --reload
```

## Automated Backend Testing

FinTrack uses pytest and FastAPI TestClient to validate backend API functionality.

Tests execute directly against the FastAPI application without requiring a running Uvicorn server.

### Testing Technologies

- pytest: Test execution and assertions
- FastAPI TestClient: In-process API testing
- HTTPX: HTTP client library
- pytest-cov: Code coverage reporting

### Test Architecture

- `backend/tests/test_main.py`: API endpoint tests
- `backend/tests/conftest.py`: Reusable test client fixtures
- `backend/pytest.ini`: Test discovery and execution configuration

### Current Test Scenarios

| Scenario | Method | Endpoint | Expected Status |
|---|---|---|---|
| Root endpoint | GET | `/` | 200 |
| Health check | GET | `/health` | 200 |
| Invalid endpoint | GET | `/invalid` | 404 |
| Unsupported HTTP method | POST | `/health` | 405 |

### Running Tests

From the repository root:

```bash
cd backend
source .venv/bin/activate
python -m pytest
```

### Code Coverage

Generate a terminal coverage report:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
python -m pytest --cov=app --cov-report=html
```

Open the HTML report on macOS:

```bash
open htmlcov/index.html
```

### Testing Practices

- Positive and negative API testing
- HTTP status code validation
- JSON response validation
- Reusable function-scoped fixtures
- Automated test discovery
- Code coverage reporting


### Incorrect Python Interpreter in VS Code

1. Open the Command Palette.
2. Select `Python: Select Interpreter`.
3. Select the interpreter located in `backend/.venv`.
4. Open a new terminal and verify the interpreter.

## Development Workflow

Development follows a feature-branch workflow:

1. Pull the latest changes from `main`.
2. Create a feature branch.
3. Implement functionality.
4. Write and execute automated tests.
5. Commit and push changes.
6. Create a pull request.
7. Review and merge changes.

## Project Roadmap

- [x] Initialize GitHub repository
- [x] Configure Python development environment
- [x] Implement FastAPI backend
- [x] Implement health check endpoint
- [x] Enable interactive API documentation
- [ ] Implement automated backend tests
- [ ] Configure continuous integration
- [ ] Implement transaction data models
- [ ] Develop transaction CRUD endpoints
- [ ] Integrate PostgreSQL database
- [ ] Develop React frontend
- [ ] Implement Playwright end-to-end tests
- [ ] Containerize application with Docker
- [ ] Configure Kubernetes deployment

## License

This project is licensed under the MIT License.