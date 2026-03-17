# AI Yoga Platform - API Documentation

## Base URL

```
http://localhost:8000
```

## Authentication

All protected endpoints require a Bearer token in the Authorization header:

```
Authorization: Bearer <access_token>
```

## Response Format

All responses are JSON:

```json
{
  "status": "success" | "error",
  "data": {} | [],
  "error": "error message if applicable"
}
```

---

## Authentication API

### 1. Register User

**Endpoint:** `POST /api/auth/register`

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "Password123!",
  "full_name": "John Yoga",
  "age": 30
}
```

**Response (200):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "email": "user@example.com",
    "full_name": "John Yoga",
    "age": 30,
    "created_at": "2024-01-01T00:00:00"
  }
}
```

### 2. Login

**Endpoint:** `POST /api/auth/login`

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "Password123!"
}
```

**Response (200):** Same as register

### 3. Refresh Token

**Endpoint:** `POST /api/auth/refresh`

**Request Body:**
```json
{
  "refresh_token": "token..."
}
```

**Response (200):**
```json
{
  "access_token": "new_token...",
  "token_type": "bearer"
}
```

### 4. Change Password

**Endpoint:** `POST /api/auth/change-password`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "old_password": "CurrentPassword123!",
  "new_password": "NewPassword123!"
}
```

**Response (200):**
```json
{
  "message": "Password changed successfully"
}
```

---

## Yoga API

### 1. Get All Poses

**Endpoint:** `GET /api/yoga/poses`

**Query Parameters:**
- `difficulty` (optional): `beginner` | `intermediate` | `advanced`
- `limit` (optional): Max results (default: 100, max: 500)

**Response (200):**
```json
[
  {
    "_id": "507f1f77bcf86cd799439011",
    "name": "Downward Dog",
    "sanskrit_name": "Adho Mukha Svanasana",
    "description": "...",
    "difficulty_level": "beginner",
    "benefits": ["stretches", "strength", "flexibility"],
    "precautions": ["not recommended for wrist injuries"],
    "duration_seconds": 60,
    "instructions": [
      {
        "step": 1,
        "description": "Start on hands and knees",
        "duration_seconds": 10
      }
    ]
  }
]
```

### 2. Search Poses

**Endpoint:** `GET /api/yoga/poses/search`

**Query Parameters:**
- `q` (required): Search query
- `limit` (optional): Max results (default: 10)

**Response (200):**
```json
{
  "results": [...],
  "count": 5
}
```

### 3. Get Specific Pose

**Endpoint:** `GET /api/yoga/poses/{pose_id}`

**Response (200):** Single pose object

### 4. Get All Programs

**Endpoint:** `GET /api/yoga/programs`

**Query Parameters:**
- `category` (optional): Filter by category
- `limit` (optional): Max results (default: 20, max: 100)

**Response (200):**
```json
[
  {
    "_id": "507f1f77bcf86cd799439011",
    "name": "7-Day Flexibility Challenge",
    "description": "...",
    "difficulty_level": "beginner",
    "category": "flexibility",
    "duration_days": 7,
    "sessions_per_week": 3,
    "total_sessions": 7,
    "benefits": ["increased flexibility", "reduced stiffness"],
    "price": 0,
    "poses": ["pose_id_1", "pose_id_2"],
    "created_at": "2024-01-01T00:00:00"
  }
]
```

### 5. Get Specific Program

**Endpoint:** `GET /api/yoga/programs/{program_id}`

**Response (200):** Single program object

### 6. Generate AI Yoga Plan

**Endpoint:** `POST /api/yoga/generate-plan`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "age": 30,
  "fitness_goal": "weight_loss",
  "experience_level": "beginner",
  "injuries": ["lower back pain"],
  "duration_weeks": 4,
  "sessions_per_week": 3
}
```

**Response (200):**
```json
{
  "goal": "weight_loss",
  "experience_level": "beginner",
  "duration_weeks": 4,
  "sessions_per_week": 3,
  "weekly_schedule": [
    {
      "day": 1,
      "poses": ["pose_id_1", "pose_id_2"],
      "duration": 45
    }
  ],
  "safety_tips": ["warm up before practice", "do not overstretch"],
  "modifications": ["knee push-ups instead of full push-ups"],
  "estimated_results": "Expected to see results in 2-3 weeks"
}
```

### 7. Search Knowledge Base

**Endpoint:** `GET /api/yoga/knowledge/search`

**Query Parameters:**
- `q` (required): Search query
- `top_k` (optional): Number of results (default: 5, max: 20)

**Response (200):**
```json
{
  "results": [
    {
      "content": "...",
      "metadata": {...},
      "distance": 0.15
    }
  ],
  "count": 3
}
```

### 8. Get Poses for Goal

**Endpoint:** `GET /api/yoga/knowledge/poses-for-goal`

**Query Parameters:**
- `goal` (required): e.g., "back pain relief", "flexibility"
- `difficulty` (optional): Difficulty level
- `limit` (optional): Max results

**Response (200):**
```json
{
  "results": [...],
  "count": 5
}
```

---

## Booking API

### 1. Get My Bookings

**Endpoint:** `GET /api/bookings/my-bookings`

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
[
  {
    "_id": "507f1f77bcf86cd799439011",
    "user_id": "user_id",
    "instructor_id": "instructor_id",
    "class_type": "hatha",
    "scheduled_time": "2024-03-20T10:00:00",
    "duration_minutes": 60,
    "status": "scheduled",
    "created_at": "2024-01-01T00:00:00"
  }
]
```

### 2. Create Booking

**Endpoint:** `POST /api/bookings/create`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "instructor_id": "507f1f77bcf86cd799439011",
  "class_type": "hatha",
  "scheduled_time": "2024-03-20T10:00:00",
  "duration_minutes": 60,
  "notes": "Beginner, flexible with timing"
}
```

**Response (201):**
```json
{
  "id": "507f1f77bcf86cd799439011",
  "message": "Booking created successfully",
  "status": "scheduled"
}
```

### 3. Cancel Booking

**Endpoint:** `POST /api/bookings/{booking_id}/cancel`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "reason": "Having conflict with another appointment"
}
```

**Response (200):**
```json
{
  "message": "Booking cancelled successfully"
}
```

### 4. Get Instructors

**Endpoint:** `GET /api/bookings/instructors/list`

**Query Parameters:**
- `limit` (optional): Max results (default: 20)

**Response (200):**
```json
[
  {
    "_id": "507f1f77bcf86cd799439011",
    "name": "Sarah Yoga Master",
    "email": "sarah@example.com",
    "bio": "Certified yoga instructor...",
    "specializations": ["vinyasa", "hatha"],
    "experience_years": 5,
    "hourly_rate": 60,
    "rating": 4.8,
    "total_sessions": 250
  }
]
```

### 5. Get Specific Instructor

**Endpoint:** `GET /api/bookings/instructors/{instructor_id}`

**Response (200):** Single instructor object

### 6. Get Instructors by Specialization

**Endpoint:** `GET /api/bookings/instructors/by-specialization/{specialization}`

**Query Parameters:**
- `limit` (optional): Max results

**Response (200):** Array of instructors

---

## AI Chat API

### 1. REST Chat

**Endpoint:** `POST /api/ai/chat`

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "message": "Which yoga poses help with back pain?",
  "context": {
    "age": 30,
    "fitness_level": "beginner",
    "injuries": ["lower back pain"]
  }
}
```

**Response (200):**
```json
{
  "response": "For lower back pain relief, I recommend these poses...",
  "follow_up_suggestions": [
    "Can you modify this for beginners?",
    "What are other poses with similar benefits?"
  ]
}
```

### 2. WebSocket Chat

**Endpoint:** `WebSocket /api/ai/ws/chat`

**Connection:**
```javascript
const ws = new WebSocket('ws://localhost:8000/api/ai/ws/chat');

ws.send(JSON.stringify({
  message: "Your question here",
  context: {}
}));

ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log(data.response);
};
```

### 3. AI Health Check

**Endpoint:** `GET /api/ai/health`

**Response (200):**
```json
{
  "status": "healthy",
  "service": "AI Yoga Coach API",
  "version": "1.0.0"
}
```

---

## Error Responses

All errors follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

### Common Error Codes

| Status | Error | Description |
|--------|-------|-------------|
| 400 | Bad Request | Invalid request body or parameters |
| 401 | Unauthorized | Missing or invalid token |
| 403 | Forbidden | Not authorized for this action |
| 404 | Not Found | Resource not found |
| 422 | Unprocessable Entity | Validation error |
| 500 | Internal Server Error | Server error |

---

## Rate Limiting

Currently no rate limiting is implemented. For production, add:
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
```

---

## Code Examples

### Python (requests)

```python
import requests

# Login
response = requests.post('http://localhost:8000/api/auth/login', json={
    'email': 'user@example.com',
    'password': 'Password123!'
})
token = response.json()['access_token']

# Get poses
headers = {'Authorization': f'Bearer {token}'}
poses = requests.get('http://localhost:8000/api/yoga/poses', headers=headers)
print(poses.json())
```

### JavaScript/TypeScript

```javascript
const token = localStorage.getItem('access_token');
const headers = { Authorization: `Bearer ${token}` };

// Get programs
const response = await fetch('http://localhost:8000/api/yoga/programs', { headers });
const programs = await response.json();
```

### cURL

```bash
# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"Password123!"}'

# Get poses with token
TOKEN="eyJhbGc..."
curl -X GET http://localhost:8000/api/yoga/poses \
  -H "Authorization: Bearer $TOKEN"
```

---

For integration help or questions, refer to the main [README.md](../README.md).
