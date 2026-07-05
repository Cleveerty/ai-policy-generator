# AI Policy Generator - Professional Document SaaS

A full-stack web application that generates professional legal and business documents using AI-powered workflows.

## 🚀 Features

- **Multi-Document Support**: Generate Privacy Policies, Terms of Service, Return Policies, Cookie Policies, Disclaimers, and Service Agreements
- **AI-Powered Generation**: Uses OpenAI API to create professional, legally sound documents
- **Multi-Language Support**: Generate documents in English, Spanish, French, German, and Portuguese
- **Multiple Export Formats**: Download generated documents as PDF or DOCX
- **User-Friendly Interface**: Intuitive multi-step form for easy document creation
- **Document Management**: View, edit, and manage your generated documents
- **Fast & Responsive**: Built with FastAPI for optimal performance

## 📋 Tech Stack

**Backend:**
- FastAPI (Python web framework)
- SQLAlchemy (ORM)
- SQLite (Database)
- OpenAI API (Document generation)
- ReportLab (PDF generation)

**Frontend:**
- HTML5, CSS3, Vanilla JavaScript
- Responsive Design
- Modern UI/UX

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+ 
- Node.js (optional, for development)
- OpenAI API Key

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create virtual environment:**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Configure environment:**
```bash
# Copy example env file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-...
```

5. **Run the application:**
```bash
python main.py
```

The application will be available at `http://localhost:8000`

### Frontend Setup

The frontend is served directly by FastAPI and accessible at:
- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📁 Project Structure

```
ai-policy-generator/
├── backend/
│   ├── app/
│   │   ├── models/          # Database models
│   │   ├── routes/          # API routes
│   │   ├── services/        # Business logic
│   │   ├── config.py        # Configuration
│   │   └── database.py      # Database setup
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment template
├── frontend/
│   ├── templates/           # HTML templates
│   ├── static/
│   │   ├── css/            # Stylesheets
│   │   └── js/             # JavaScript files
└── README.md               # This file
```

## 🔌 API Endpoints

### Documents

- **POST** `/api/documents/generate` - Generate a new document
- **GET** `/api/documents` - List all documents
- **GET** `/api/documents/{id}` - Get specific document
- **POST** `/api/documents/{id}/export` - Export document
- **DELETE** `/api/documents/{id}` - Delete document

### Health

- **GET** `/api/health` - Health check endpoint

## 📝 Usage

1. **Open the web interface**: Navigate to `http://localhost:8000`

2. **Select a document type**: Choose from 6 different document templates

3. **Provide information**: Fill in your company details and preferences

4. **Generate**: Let AI create your professional document

5. **Export**: Download as PDF, DOCX, or copy to clipboard

## 🔑 Environment Variables

Create a `.env` file in the `backend` directory:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Database Configuration
DATABASE_URL=sqlite:///./documents.db

# Application Configuration
APP_NAME=AI Policy Generator
APP_VERSION=1.0.0
DEBUG=True

# CORS Configuration
ALLOWED_ORIGINS=http://localhost:8000,http://localhost:3000

# JWT Configuration
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## 🚀 Deployment

### Docker Deployment

Build and run with Docker:

```bash
# Build image
docker build -t ai-policy-generator .

# Run container
docker run -p 8000:8000 --env-file .env ai-policy-generator
```

### Production Deployment

For production:

1. Update `SECRET_KEY` in `.env`
2. Set `DEBUG=False`
3. Configure proper database (PostgreSQL recommended)
4. Set up HTTPS/SSL
5. Use a production ASGI server (Gunicorn with Uvicorn workers)

```bash
pip install gunicorn

gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
```

## 🧪 Testing

Run tests (when implemented):

```bash
pytest
```

## 🐛 Troubleshooting

**Issue**: `OpenAI API key not found`
- **Solution**: Ensure `OPENAI_API_KEY` is set in your `.env` file

**Issue**: Database errors
- **Solution**: Delete `documents.db` and restart the application

**Issue**: CORS errors
- **Solution**: Verify `ALLOWED_ORIGINS` in `.env` matches your frontend URL

## 📚 API Documentation

Once the application is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- OpenAI for powerful document generation capabilities
- FastAPI for the excellent web framework
- Community for feedback and contributions

## 📧 Support

For issues, questions, or suggestions, please open an issue on GitHub or contact the development team.

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Status**: Active Development
