# Backend README

# FastAPI Yoga Platform Backend

A high-performance async FastAPI backend for the AI-powered Yoga Platform with MongoDB integration, OpenAI AI coaching, and REST APIs suitable for web and mobile apps.

## Features

- ✅ Async/await with FastAPI
- ✅ JWT authentication
- ✅ MongoDB with Motor async driver
- ✅ OpenAI GPT integration via LangChain
- ✅ Vector database (Chroma) for RAG
- ✅ WebSocket support for real-time chat
- ✅ Comprehensive error handling
- ✅ CORS protection
- ✅ Pydantic data validation

## Quick Start

### Prerequisites
- Python 3.9+
- MongoDB
- OpenAI API key

### Installation

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env with your configuration

# Run the server
python -m uvicorn app.main:app --reload
```

Server will be available at `http://localhost:8000`

## Project Structure

```
app/
├── main.py              # FastAPI application entry point
├── config.py            # Configuration settings
├── api/                 # API routes
│   ├── auth_routes.py   # Authentication endpoints
│   ├── yoga_routes.py   # Yoga endpoints
│   ├── booking_routes.py # Booking endpoints
│   └── ai_routes.py     # AI chat endpoints
├── models/              # MongoDB data models
├── schemas/             # Pydantic validation schemas
├── services/            # Business logic
├── ai/                  # AI integration
│   ├── yoga_agent.py    # LangChain yoga agent
│   ├── rag_pipeline.py  # RAG system
│   └── prompt_templates.py
├── database/            # Database setup
│   ├── mongo.py         # MongoDB connection
│   └── vector_db.py     # Vector database setup
└── utils/               # Utilities
    └── auth_utils.py    # JWT and auth utilities
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/refresh` - Refresh token
- `POST /api/auth/change-password` - Change password

### Yoga
- `GET /api/yoga/poses` - Get all poses
- `GET /api/yoga/posesearch` - Search poses
- `GET /api/yoga/programs` - Get programs
- `POST /api/yoga/generate-plan` - Generate AI plan

### Bookings
- `GET /api/bookings/my-bookings` - Get user bookings
- `POST /api/bookings/create` - Create booking
- `GET /api/bookings/instructors/list` - Get instructors

### AI
- `POST /api/ai/chat` - Chat with AI
- `WebSocket /api/ai/ws/chat` - WebSocket chat

## Environment Variables

```env
# API
DEBUG=true
PORT=8000

# Database
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=yoga_platform

# Authentication
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# OpenAI
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4

# Vector DB
VECTOR_DB_PATH=./chroma_db
```

## Development

### Running Tests
```bash
pytest
```

### Format Code
```bash
black app/
isort app/
```

### Type Checking
```bash
mypy app/
```

## Deployment

### Docker
```bash
docker build -t yoga-backend .
docker run -p 8000:8000 yoga-backend
```

### With docker-compose
```bash
docker-compose up -d backend
```

## Documentation

- Full API docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Common Issues

**MongoDB connection error:**
- Ensure MongoDB is running
- Check MONGODB_URL in .env

**OpenAI API error:**
- Verify API key is valid
- Check account has credits

**Port already in use:**
- Change PORT in .env or use `--port 8001`

## License

MIT

## Author

Built with ❤️ for yoga lovers
