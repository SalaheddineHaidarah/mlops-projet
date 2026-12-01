# MLOps Project

A small machine-learning application that connects a scikit-learn model to a FastAPI prediction service. It includes a training script, MLflow artifacts, a Docker image definition, API tests, and a GitHub Actions workflow.

The project demonstrates how training and inference components fit together. Its training dataset contains four labeled examples, so predictive performance has not been established by that dataset alone.

## How it works

```text
train.py → RandomForestClassifier → MLflow experiment artifacts
model/   → FastAPI application   → POST /predict → integer prediction
```

`app.py` loads the checked-in `model/` directory with `mlflow.sklearn.load_model` when the application starts. Each prediction request is validated with Pydantic, converted into a pandas DataFrame, and passed to the loaded model.

## Main files

| Path | Purpose |
| --- | --- |
| `app.py` | Health endpoint, input schema, and prediction API |
| `train.py` | Example training run and MLflow model logging |
| `model/` | Saved model, MLflow metadata, and pinned model dependencies |
| `test_app.py` | API tests using FastAPI's TestClient |
| `Dockerfile` | Python 3.11 container running Uvicorn |
| `.github/workflows/ci.yml` | Pre-commit checks and pytest on pushes and pull requests to `main` |

## Run locally

Use Python 3.11 and run commands from the repository root so the application can find `model/`.

```bash
git clone https://github.com/SalaheddineHaidarah/mlops-projet.git
cd mlops-projet
python -m venv .venv
```

Activate the environment in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the model, API, and test dependencies, then start the server:

```bash
python -m pip install --upgrade pip
python -m pip install -r model/requirements.txt
python -m pip install fastapi uvicorn pydantic pytest httpx
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open the interactive API documentation at [localhost:8000/docs](http://127.0.0.1:8000/docs).

## API examples

Check service health:

```bash
curl http://127.0.0.1:8000/
```

The response is `{"status":"API is operational"}`.

Request a prediction using two numeric features:

```bash
curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d '{"feature1":1.5,"feature2":5.0}'
```

The response contains an integer under the `prediction` key. These examples use Bash quoting. On Windows, use `curl.exe` for the curl executable; the interactive `/docs` page also provides a request form.

## Train a model

```bash
python train.py
```

The script trains a `RandomForestClassifier` with 100 estimators and `random_state=42` on the four examples defined in the file. It records the model in the MLflow experiment `mlops-quickstart`.

Training creates MLflow run artifacts; it does **not** replace the checked-in `model/` directory used by the API. Deploying a newly trained model requires explicitly selecting and exporting its artifacts to that serving location.

## Run with Docker

```bash
docker build -t mlops-projet .
docker run --rm -p 127.0.0.1:8000:8000 mlops-projet
```

The container runs Uvicorn on port 8000. The command above publishes that port on the host's loopback interface.

## Tests and CI

```bash
python -m pytest
```

The tests check the health response and confirm that a valid prediction request returns a successful response containing `prediction`. They do not evaluate model accuracy. GitHub Actions is configured to run pre-commit checks and pytest with Python 3.11.

## Possible next steps

- Evaluate the model on a larger dataset with a held-out test set.
- Add authentication and access controls for deployment.
- Pin API and test dependencies consistently across local development, Docker, and CI.
- Define an explicit process for promoting a trained model into the API.
