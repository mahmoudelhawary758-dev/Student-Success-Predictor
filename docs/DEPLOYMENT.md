# Deployment Guide

## Option A: Render

1. Create a GitHub repository and push the project.
2. Sign in to Render and create a new Blueprint connected to the repository.
3. Confirm the settings from `render.yaml`:
   - Build: `pip install -r requirements.txt && python train_model.py`
   - The included CSV lets the build regenerate the model with the deployment environment's installed scikit-learn version.
   - Start: Gunicorn bound to `0.0.0.0:$PORT`
   - Health check: `/health`
4. Deploy and wait for the service to become live.
5. Open `https://YOUR-SERVICE.onrender.com/health`. Expected response: `{"status":"ok","model_ready":true}`.
6. Open the root URL and submit a test student profile.

The provider creates the actual public URL. A URL is not available until deployment is completed in an account with access to the repository. Free hosting may sleep when idle and take time to wake; check the current provider plan and limits before the demo.

## Option B: Docker

```bash
docker build -t student-success-predictor .
docker run --rm -p 8000:8000 student-success-predictor
```

Visit `http://127.0.0.1:8000`. Docker runs Gunicorn and binds to port 8000 in the container.

## Option C: Local development

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Visit `http://127.0.0.1:5000`. The Flask development server is for local demonstration only; use Gunicorn or another production WSGI server when hosted.

## Pre-demo checks

- `/health` returns HTTP 200 and `model_ready: true`.
- The home page loads.
- A valid profile returns a result.
- An invalid profile displays a validation error.
- `/api/predict` returns JSON for a valid JSON request.
- Keep a local Docker or local Flask demo available in case the hosted service is unavailable.
