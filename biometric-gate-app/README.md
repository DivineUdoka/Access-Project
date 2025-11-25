
# EKSU Biometric Gate — Local Web App (Starter)

This is a minimal starter you can run entirely **offline** to develop your EKSU gate biometric system.

## Stack
- **Backend:** FastAPI + SQLite (simulates fingerprint via a device bridge stub)
- **Frontend:** Static HTML + vanilla JS fetch calls
- **Auth:** Simple `X-API-KEY` header as `username:password`

> Replace the simulated device bridge with your vendor SDK bridge later.

## Quickstart

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Bootstrap admin:
```bash
curl -X POST http://127.0.0.1:8000/auth/bootstrap -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

Open `frontend/index.html` in your browser and use the API base URL `http://127.0.0.1:8000` and API key `admin:admin123`.

## Replacing the Device Bridge

- Create a small Windows service that wraps your **fingerprint SDK** (ZKTeco/Lumidigm).
- Expose HTTP endpoints (`/capture`, `/match`) returning **ANSI/ISO templates** or vendor score.
- Update `backend/device_bridge.py` to call that local service instead of simulating data.

## Tables

- `users(id, username, password_hash, role)`
- `people(id, full_name, matric_no, category, fingerprint_template, created_at)`
- `access_logs(id, person_id, timestamp, gate, decision, similarity_score, operator, note)`

## Decision Threshold

`decision.DEFAULT_THRESHOLD = 0.75` (demo). Choose a real threshold after ROC analysis on your device.

## Security (Local Dev)

- Rotate admin password.
- Run behind LAN; no Internet exposure.
- Switch to JWT and RBAC for production.
