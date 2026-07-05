# Quick Start Guide

## 🚀 Quick Start (Windows)

1. **Run the setup script:**
```bash
setup.bat
```

2. **Edit configuration:**
```bash
Edit backend\.env and add your OpenAI API key
```

3. **Start the server:**
```bash
cd backend
venv\Scripts\activate
python main.py
```

4. **Open in browser:**
```
http://localhost:8000
```

---

## 🚀 Quick Start (Linux/Mac)

1. **Run the setup script:**
```bash
chmod +x setup.sh
./setup.sh
```

2. **Edit configuration:**
```bash
Edit backend/.env and add your OpenAI API key
```

3. **Start the server:**
```bash
cd backend
source venv/bin/activate
python main.py
```

4. **Open in browser:**
```
http://localhost:8000
```

---

## 🐳 Docker Quick Start

1. **Create .env file:**
```bash
cp backend/.env.example .env
# Edit .env and add your OpenAI API key
```

2. **Build and run:**
```bash
docker-compose up --build
```

3. **Open in browser:**
```
http://localhost:8000
```

---

## 📝 First Time Setup Checklist

- [ ] Python 3.8+ installed
- [ ] OpenAI API key obtained
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] .env file configured
- [ ] Application running on http://localhost:8000

---

## 💡 Tips

- The API documentation is available at http://localhost:8000/docs
- Check the database at `backend/documents.db`
- Logs will be printed to the console
- Use Ctrl+C to stop the server

---

For more information, see [README.md](README.md)
