# AI Yoga Booking SaaS

Production-ready full-stack Yoga Booking platform with AI coaching, FastAPI backend, Next.js frontend, MongoDB persistence, and LangChain + Chroma AI retrieval.

## Tech Stack

### Frontend
- Next.js (Pages Router)
- TypeScript
- Tailwind CSS
- ShadCN-style UI primitives (`frontend/components/ui`)
- Framer Motion

### Backend
- FastAPI (async APIs)
- Python
- JWT auth

### Data & AI
- MongoDB
- OpenAI API
- LangChain
- Chroma vector database

---

## Core Product Features

- Modern wellness landing page (`/`)
- User authentication (register/login/JWT/profile)
- Yoga programs and pose library
- 4-step yoga booking flow (`/bookings`)
- AI Yoga Coach chat (`/ai-coach`)
- User dashboard (`/dashboard`)
- Admin panel with analytics and management (`/admin`)

---

## Project Structure

```text
frontend/
  components/
    ui/
      button.tsx
      card.tsx
      input.tsx
      badge.tsx
    DashboardShell.tsx
    ChatInterface.tsx
    ...
  pages/
    index.tsx
    bookings/index.tsx
    ai-coach/index.tsx
    poses/index.tsx
    poses/[id]/index.tsx
    programs/index.tsx
    dashboard/index.tsx
    admin/index.tsx
    auth/login/index.tsx
    auth/register/index.tsx
  services/
    api.ts
    api-services.ts

backend/
  app/
    main.py
    api/
      auth_routes.py
      yoga_routes.py
      booking_routes.py
      ai_routes.py
      admin_routes.py
      dependencies.py
    models/
    schemas/
    services/
    ai/
    database/
      mongo.py
      vector_db.py
      seed_data.py
```

---

## Local Setup

### 1) Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set `.env`:

```env
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=yoga_platform
SECRET_KEY=change-me
OPENAI_API_KEY=sk-...
VECTOR_DB_PATH=./chroma_db
```

Run backend:

```bash
python -m uvicorn app.main:app --reload --port 8000
```

Seed sample data:

```bash
python -m app.database.seed_data
```

### 2) Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at `http://localhost:3000`.

---

## API Overview

### Auth
- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/auth/refresh`
- `POST /api/auth/change-password` (auth)
- `GET /api/auth/me` (auth)

### Yoga
- `GET /api/yoga/poses`
- `GET /api/yoga/poses/search`
- `GET /api/yoga/poses/{id}`
- `GET /api/yoga/programs`
- `POST /api/yoga/generate-plan`

### Bookings
- `POST /api/bookings/create` (auth)
- `GET /api/bookings/my-bookings` (auth)
- `PUT /api/bookings/{id}` (auth)
- `POST /api/bookings/{id}/cancel` (auth)
- `GET /api/bookings/instructors/list`
- `GET /api/bookings/instructors/{id}/available-slots?date=YYYY-MM-DD`

### AI Coach
- `POST /api/ai/chat` (auth)
- `WS /api/ai/ws/chat`

### Admin
- `GET /api/admin/analytics` (auth)
- `GET /api/admin/programs` (auth)
- `POST /api/admin/programs` (auth)
- `GET /api/admin/instructors` (auth)
- `POST /api/admin/instructors` (auth)
- `GET /api/admin/bookings` (auth)

---

## Notes

- Domain is strictly Yoga-focused (programs, poses, instructors, AI coach, bookings).
- If MongoDB is unavailable, data APIs will fail; run MongoDB and seed data for full functionality.
- Admin endpoints are authenticated; role-based authorization can be added on top.
