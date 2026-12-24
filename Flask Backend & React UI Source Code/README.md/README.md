# Deliverable 1 — Flask Backend & React UI Source Code

Backend: `cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && cp .env.example .env`. Edit `.env` and set strong secrets and an admin password, then run `python run.py`.

Frontend: `cd frontend && npm install && cp .env.example .env`; edit `VITE_API_URL`, then `npm run dev -- --host 0.0.0.0`.

API routes: POST `/api/auth/register`, POST `/api/auth/login`, GET `/api/auth/me`, GET `/api/restaurants`, GET `/api/menu`, POST `/api/orders`, GET `/api/orders/mine`, GET `/api/admin/orders`, POST `/api/admin/menu`, PATCH `/api/admin/orders/<id>`.

This is the Flask/React application baseline. JSON persistence is for local testing; Deliverable 2 supplies DynamoDB table scripts and integration needs to be wired before production use.
