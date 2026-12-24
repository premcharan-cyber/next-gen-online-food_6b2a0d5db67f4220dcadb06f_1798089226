# Spice Route – Part 1
Flask REST API + React/Vite/Tailwind customer UI.

## Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and replace both secrets and the admin password.
python run.py
```
Health check: `http://YOUR_SERVER:5000/api/health`

## Frontend
```bash
cd frontend
npm install
echo 'VITE_API_URL=http://YOUR_SERVER:5000/api' > .env
npm run dev -- --host 0.0.0.0
```
Vite development server uses port 5173. For production, build with `npm run build` and serve `dist` through Nginx (Part 5).

## API endpoints
- POST `/api/auth/register`
- POST `/api/auth/login`
- GET `/api/auth/me`
- GET `/api/foods`, GET `/api/kitchens`
- POST `/api/orders`, GET `/api/orders/mine`
- GET `/api/admin/orders`
- POST `/api/admin/foods`, DELETE `/api/admin/foods/<id>`
- PATCH `/api/admin/orders/<id>/status`

This Part 1 starter uses local JSON persistence so it can be tested before Part 2 migrates persistence to DynamoDB. Do not use the JSON store for multi-worker production. Configure DynamoDB and SNS in Parts 2 and 3. Use HTTPS, a restricted CORS origin, strong secrets, and an EC2 IAM role before production.
