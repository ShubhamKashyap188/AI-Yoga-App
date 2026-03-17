# Yoga Platform - Setup Guide

## Prerequisites

Before you start, ensure you have the following installed:

- **Python 3.9+** - [Download](https://www.python.org/downloads/)
- **Node.js 18+** - [Download](https://nodejs.org/)
- **MongoDB** - [Download](https://www.mongodb.com/try/download/community) or use [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
- **Git** - [Download](https://git-scm.com/)
- **Code Editor** - VS Code recommended

## Step 1: Clone and Setup Project

```bash
# Clone the repository
git clone <repository-url>
cd "AI Yoga App"

# Create backend and frontend directories
mkdir -p backend frontend
```

## Step 2: Backend Setup

### 2.1 Create Python Virtual Environment

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 2.2 Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2.3 Setup Environment Variables

```bash
# Copy example env file
cp .env.example .env

# Edit the .env file with your values
```

**Update these values in `.env`:**

```env
# OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-api-key-here
OPENAI_MODEL=gpt-4

# MongoDB Configuration
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=yoga_platform

# Security
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256

# Server
DEBUG=true
PORT=8000
RELOAD=true

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000
```

### 2.4 Initialize MongoDB

#### Option A: Local MongoDB

```bash
# macOS (with Homebrew)
brew services start mongodb-community

# Linux
sudo systemctl start mongod

# Windows
mongod
```

#### Option B: MongoDB Atlas (Cloud)

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create free account
3. Create new cluster
4. Get connection string
5. Update `MONGODB_URL` in `.env`:
```env
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
```

### 2.5 Test Backend Connection

```bash
# In backend directory
python -m uvicorn app.main:app --reload
```

Backend should be running at `http://localhost:8000`

### 2.6 Verify Backend is Working

Open in browser: `http://localhost:8000/docs`

You should see the interactive API documentation (Swagger UI).

## Step 3: Frontend Setup

### 3.1 Install Node Dependencies

```bash
cd frontend
npm install
```

### 3.2 Setup Environment Variables

```bash
# Copy env template
cp .env.example .env.local

# Edit the file
```

**Update `.env.local`:**

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=Yoga Flow
```

### 3.3 Test Frontend

```bash
# In frontend directory
npm run dev
```

Frontend should be running at `http://localhost:3000`

## Step 4: Database Initialization

### 4.1 Create Sample Data

Create a `seed.py` file in backend:

```python
import asyncio
from bson.objectid import ObjectId
from app.database.mongo import connect_to_mongo, get_database
from app.models.models import YogaPose, YogaProgram

async def seed_database():
    await connect_to_mongo()
    db = get_database()
    
    # Create sample poses
    poses_collection = db.get_collection("yoga_poses")
    
    sample_poses = [
        YogaPose(
            name="Downward Dog",
            sanskrit_name="Adho Mukha Svanasana",
            description="A fundamental yoga pose",
            difficulty_level="beginner",
            benefits=["Stretches hamstrings", "Strengthens arms"],
            precautions=["Avoid if wrist injury"],
            duration_seconds=60,
            instructions=[
                {"step": 1, "description": "Start on hands and knees"},
                {"step": 2, "description": "Lift hips up and back"}
            ]
        ),
        # Add more poses...
    ]
    
    for pose in sample_poses:
        await poses_collection.insert_one(pose.to_dict())
    
    print(f"✅ Seeded {len(sample_poses)} poses")

if __name__ == "__main__":
    asyncio.run(seed_database())
```

Run seeding:
```bash
python seed.py
```

## Step 5: AI Configuration

### 5.1 Get OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or login
3. Go to API keys page
4. Create new secret key
5. Copy and add to `.env` as `OPENAI_API_KEY`

### 5.2 Verify LangChain Setup

The application uses:
- **LangChain** for AI orchestration
- **Chroma** for vector database (stores locally by default)

No additional setup needed - it's auto-initialized.

## Step 6: Full Application Test

### 6.1 Test Authentication

```bash
# In another terminal, use curl or Postman
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "TestPassword123",
    "full_name": "Test User"
  }'
```

### 6.2 Test Frontend Registration

1. Open `http://localhost:3000`
2. Click "Sign Up"
3. Register with test account
4. Should redirect to dashboard

### 6.3 Test AI Chat

1. Go to "AI Coach" page
2. Type a message like "What yoga poses help with flexibility?"
3. Should get AI response

## Troubleshooting

### Backend won't start

```bash
# Check if port 8000 is in use
lsof -i :8000

# Kill process on port 8000 (macOS/Linux)
kill -9 <PID>

# Or use different port
python -m uvicorn app.main:app --port 8001
```

### MongoDB connection error

```bash
# Check if MongoDB is running
mongosh

# If connection refused, ensure MongoDB service is running
# macOS
brew services start mongodb-community

# Linux
sudo systemctl start mongod
```

### Frontend can't reach backend

1. Check if backend is running on port 8000
2. Verify `.env.local` has correct `NEXT_PUBLIC_API_URL`
3. Check browser console for CORS errors
4. Restart frontend: `npm run dev`

### OpenAI API errors

```bash
# Verify API key
python -c "import os; print(os.getenv('OPENAI_API_KEY'))"

# Test API connection
curl -X POST https://api.openai.com/v1/models \
  -H "Authorization: Bearer YOUR_KEY_HERE" \
  -H "Content-Type: application/json" | python -m json.tool
```

## Development Tips

### 1. Using VS Code

Install extensions:
- ES7+ React/Redux/React-Native snippets
- Python
- Tailwind CSS IntelliSense
- Thunder Client (API testing)

### 2. Hot Reload

Both backend and frontend support hot reload:
- Backend: Auto-reloads on file changes (with `--reload`)
- Frontend: Auto-refreshes on file changes

### 3. Database Management

Using MongoDB Compass GUI:
1. Download [MongoDB Compass](https://www.mongodb.com/products/compass)
2. Connect to `mongodb://localhost:27017`
3. Browse collections visually

### 4. API Testing

Use Postman or Thunder Client:
1. Set base URL to `http://localhost:8000`
2. Create requests for each endpoint
3. Test authentication flow

### 5. Browser DevTools

- Open Chrome DevTools (F12)
- Go to Network tab to see API calls
- Use React DevTools to inspect components

## Next Steps

1. **Explore Features:**
   - Create a user account
   - Browse yoga programs
   - Try AI chat
   - Book an instructor session

2. **Customize:**
   - Update logo and colors in Tailwind
   - Add more yoga poses to database
   - Configure email notifications

3. **Deploy:**
   - See [DEPLOYMENT.md](DEPLOYMENT.md) for cloud deployment

4. **Development:**
   - See [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for API reference
   - Add new features as needed

## Getting Help

- **Backend Issues:** Check FastAPI logs and MongoDB connection
- **Frontend Issues:** Check browser console for errors
- **AI Issues:** Verify OpenAI API key and quota
- **Database Issues:** Use MongoDB Compass to inspect data

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [Tailwind CSS](https://tailwindcss.com/)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [OpenAI API](https://platform.openai.com/docs/api-reference)
- [LangChain](https://python.langchain.com/)

---

**You're all set! Start developing your yoga platform! 🧘‍♀️**
