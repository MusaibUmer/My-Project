# JARVIS AI - Desktop Voice Assistant

[![Python Version](https://img.shields.io/badge/python-3.12%2B-blue)](https://www.python.org/downloads/)
[![React](https://img.shields.io/badge/react-18%2B-61dafb)](https://react.dev/)
[![FastAPI](https://img.shields.io/badge/fastapi-0.104%2B-009485)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A production-ready AI-powered desktop voice assistant inspired by JARVIS from Iron Man. Control your Windows laptop using voice commands, interact with local LLM via Ollama, and manage tasks with an intelligent agent.

## Features

### 🎤 Voice Assistant
- Wake word detection ("Hey Jarvis")
- Speech-to-Text recognition
- Text-to-Speech responses
- Continuous listening mode
- Command history tracking

### 🤖 AI Chat
- Chat with local LLM (Ollama - llama3/mistral)
- Context-aware conversations
- Chat history with persistence
- Streaming responses
- Markdown rendering

### 🖥️ Desktop Control
- Launch applications (Chrome, VS Code, Notepad, Calculator, etc.)
- Close applications
- System control (shutdown, restart, lock, sleep)
- Volume and brightness control
- Screenshot and screen recording
- Window management

### 🌐 Browser Automation
- Google search
- YouTube search
- Website navigation
- Play music
- Gmail integration

### 📁 File Management
- Create/delete folders and files
- Move and rename files
- File searching
- Batch operations

### 💾 Memory System
- User preferences storage
- Conversation history
- Long-term memory
- Personal notes
- Task and reminder management

### 🤖 AI Agent Features
- Task planning and execution
- Multi-step reasoning
- Tool calling
- Autonomous task execution
- Goal tracking

### 📊 Dashboard UI
- Modern JARVIS-inspired design
- Glassmorphism effects
- Dark theme
- Voice wave animations
- AI avatar
- Sidebar navigation
- Chat interface
- System monitoring

### 📈 System Monitoring
- CPU usage tracking
- RAM usage monitoring
- Disk space display
- Battery percentage
- Internet connectivity status
- Running processes list

### 🔒 Security
- User authentication (JWT)
- Protected APIs
- Command validation
- Secure credential storage

## Project Structure

```
jarvis-ai/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── utils/
│   │   └── core/
│   ├── requirements.txt
│   ├── .env.example
│   └── run.py
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── hooks/
│   │   ├── context/
│   │   ├── styles/
│   │   └── App.jsx
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
├── docs/
│   ├── API.md
│   ├── INSTALLATION.md
│   ├── DEPLOYMENT.md
│   └── DEVELOPMENT.md
└── docker-compose.yml
```

## Quick Start

### Prerequisites
- Windows 10/11
- Python 3.12+
- Node.js 18+
- Ollama (with llama3 or mistral model)

### Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python run.py
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

### Access the Application

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Configuration

### Environment Variables (.env)

```env
# Backend
DATABASE_URL=sqlite:///./jarvis.db
OLLAMA_API_URL=http://localhost:11434
OLLAMA_MODEL=llama3
SECRET_KEY=your-secret-key-here
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24

# Frontend
VITE_API_URL=http://localhost:8000
```

## API Documentation

Full API documentation available at: `/docs/API.md`

Key endpoints:
- `POST /api/auth/login` - User authentication
- `GET/POST /api/chat` - Chat with AI
- `POST /api/voice/transcribe` - Speech-to-Text
- `POST /api/voice/synthesize` - Text-to-Speech
- `POST /api/commands/execute` - Execute system commands
- `GET /api/system/monitor` - Get system metrics
- `GET/POST /api/memory` - Memory management

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username VARCHAR UNIQUE NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    hashed_password VARCHAR NOT NULL,
    preferences JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Conversations Table
```sql
CREATE TABLE conversations (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    title VARCHAR,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### Messages Table
```sql
CREATE TABLE messages (
    id INTEGER PRIMARY KEY,
    conversation_id INTEGER NOT NULL,
    role VARCHAR (user/assistant),
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (conversation_id) REFERENCES conversations(id)
);
```

### Memories Table
```sql
CREATE TABLE memories (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    category VARCHAR,
    content TEXT NOT NULL,
    importance_score FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### Tasks Table
```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    title VARCHAR NOT NULL,
    description TEXT,
    status VARCHAR (pending/in_progress/completed),
    priority VARCHAR (low/medium/high),
    due_date TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### Command Logs Table
```sql
CREATE TABLE command_logs (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    command VARCHAR NOT NULL,
    status VARCHAR (success/failed),
    response TEXT,
    execution_time FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## Development

### Running Tests

```bash
# Backend tests
cd backend
pytest tests/ -v

# Frontend tests
cd frontend
npm run test
```

### Linting and Formatting

```bash
# Backend
black app/
flake8 app/
mypy app/

# Frontend
npm run lint
npm run format
```

## Deployment

See `docs/DEPLOYMENT.md` for production deployment instructions.

## Architecture

```
┌─────────────────┐
│  React Frontend │
│  (Vite + Tail)  │
└────────┬────────┘
         │ HTTP/WebSocket
         ▼
┌──────────────────┐
│  FastAPI Backend │
│  (Python 3.12)   │
└────┬──────┬──────┘
     │      │
     ▼      ▼
┌────────────────────┐   ┌──────────────────┐
│  SQLite Database   │   │  Ollama Local LLM│
│  (Memory Store)    │   │  (llama3/mistral)│
└────────────────────┘   └──────────────────┘
         ▲
         │
┌────────┴──────────────┐
│  Desktop Automation   │
│  (PyAutoGUI/CV2)      │
└───────────────────────┘
```

## Technologies

### Backend
- **Framework**: FastAPI
- **Database**: SQLite + SQLAlchemy
- **AI**: Ollama API
- **Voice**: SpeechRecognition + pyttsx3
- **Desktop**: PyAutoGUI + OpenCV
- **Auth**: JWT
- **Server**: Uvicorn

### Frontend
- **Framework**: React 18+
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **HTTP**: Axios
- **Router**: React Router v6
- **Animations**: Framer Motion
- **State**: Context API

## Coding Standards

- **Clean Architecture**: Separation of concerns
- **SOLID Principles**: Single responsibility, Open/closed, Liskov substitution, Interface segregation, Dependency inversion
- **Type Hints**: Full type annotations (Python)
- **Documentation**: Comprehensive docstrings and comments
- **Testing**: Unit and integration tests
- **Performance**: Optimized queries and caching

## Security Best Practices

1. **Authentication**: JWT with secure token generation
2. **CORS**: Configured for localhost development
3. **Input Validation**: Pydantic schemas for all inputs
4. **Command Validation**: Whitelist of allowed commands
5. **Error Handling**: No sensitive info in error messages
6. **Logging**: Secure logging without credentials
7. **Database**: Parameterized queries to prevent SQL injection
8. **Environment**: Sensitive config in .env files

## Future Improvements

- [ ] Multi-user support with role-based access
- [ ] Voice profile customization
- [ ] Advanced NLP for context understanding
- [ ] Machine learning for command prediction
- [ ] Cloud sync for cross-device support
- [ ] Plugin system for extensibility
- [ ] Mobile app companion
- [ ] Advanced analytics and reporting
- [ ] Integration with smart home devices
- [ ] Multilingual support

## Contributing

Contributions are welcome! Please follow the coding standards and submit a PR.

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open a GitHub issue.

## Author

Musaib Umer - Senior AI Engineer & Full Stack Developer

---

**Made with ❤️ for productive developers**
