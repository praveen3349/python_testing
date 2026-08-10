# DeployTest – Flask Hosting Test Website

A small production-ready Flask website for testing Git-based deployment, Python hosting,
environment variables, health checks, and reverse proxy/SSL setup.

## Project structure

```text
DeployTest/
├── app.py
├── requirements.txt
├── Procfile
├── runtime.txt
├── Dockerfile
├── .gitignore
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Run locally

```bash
python -m venv venv
```

Windows:

```powershell
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

Health check:

```text
http://127.0.0.1:5000/health
```

API:

```text
http://127.0.0.1:5000/api/status
```

## Production

```bash
gunicorn --bind 0.0.0.0:5000 app:app
```

## Environment variable

You can set:

```text
ENVIRONMENT=production
PORT=5000
```

## Deployment test checklist

1. Push this folder to GitHub.
2. Connect the repository to your deployment/hosting platform.
3. Install from `requirements.txt`.
4. Start with `gunicorn app:app`.
5. Expose the configured application port.
6. Open `/` and confirm the dashboard loads.
7. Open `/health` and confirm `"status": "healthy"`.
8. Confirm CSS and JavaScript load correctly.
9. Configure your domain and HTTPS.
