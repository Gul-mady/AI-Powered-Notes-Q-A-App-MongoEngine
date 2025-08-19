# 📝 Notes App (FastAPI + MongoDB + OpenAI Integration)

A modern **Notes Management Application** built with **FastAPI**, **MongoDB with MongoEngine ODM**, and **JWT authentication**.
It allows users to **sign up, log in, create, update, delete, and view notes**.
Additionally, it integrates with **OpenAI GPT-3.5/4** to generate AI-powered **summaries** and **answers to questions** based on your stored notes.

## 🚀 Features

* ✅ User Authentication with JWT (Signup & Login)
* ✅ Secure Password Hashing with bcrypt
* ✅ CRUD operations for Notes (Create, Read, Update, Delete)
* ✅ Protected Routes with Dependencies
* ✅ **MongoEngine ODM** for better database operations
* ✅ AI Integration:
  * Summarize stored notes
  * Ask questions from your notes using GPT-3.5 / GPT-4
* ✅ MongoDB Atlas / Local MongoDB support
* ✅ Modular project structure for scalability
* ✅ Search functionality across notes
* ✅ Tag-based organization

## 📂 Project Structure

```
app/
├── config/
│   ├── database.py     # MongoDB connection with MongoEngine
│   └── settings.py     # Environment variables and configurations
├── models/
│   ├── auth_model.py       # User schemas (Pydantic + MongoEngine)
│   └── note_model.py       # Note schemas (Pydantic + MongoEngine)
├── services/
│   ├── auth_service.py     # Authentication business logic
│   └── note_service.py     # Note operations and AI features
├── routes/
│   ├── auth_routes.py      # Authentication endpoints
│   └── notes_routes.py     # Note-related endpoints
├── utils/
│   ├── deps.py            # Dependencies and middleware
│   ├── hash.py            # Password hashing utilities
│   ├── jwt.py             # JWT token handling
│   ├── serializers.py     # Data serialization
│   └── ai_service.py      # OpenAI integration
└── main.py                # FastAPI application setup
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/notes-app-fastapi.git
cd notes-app-fastapi
```

### 2. Create Virtual Environment & Install Dependencies

```bash
python -m venv venv
source venv/bin/activate  # For Linux/Mac
venv\Scripts\activate     # For Windows
pip install -r requirements.txt
```

### 3. Setup Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
# MongoDB Configuration
MONGO_URL=mongodb+srv://<username>:<password>@cluster0.xxxxx.mongodb.net
DB_NAME=notes_app

# JWT Configuration
SECRET_KEY=your_secure_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo  # or gpt-4 if available
```

---

## ▶️ Running the Project

```bash
uvicorn app.main:app --reload
```

API will be available at:
👉 [http://localhost:8000/docs](http://localhost:8000/docs) (Swagger UI)
👉 [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 📌 API Endpoints

## 🔑 Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/auth/signup` | Register a new user |
| `POST` | `/api/v1/auth/login` | Login and get JWT token |

## 📝 Notes

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/notes/create_note` | Create a new note |
| `GET` | `/api/v1/notes/all_notes` | Get all user's notes |
| `GET` | `/api/v1/notes/{note_id}` | Get a specific note |
| `PUT` | `/api/v1/notes/update_note/{note_id}` | Update a note |
| `DELETE` | `/api/v1/notes/delete_note/{note_id}` | Delete a note |
| `GET` | `/api/v1/notes/search/` | Search notes by query |

## 🤖 AI Features

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/notes/summary/{note_id}` | Get AI summary of a note |
| `POST` | `/api/v1/notes/question` | Ask AI a question about your notes |

---

## 📮 Example Requests

### 1. Signup
```http
POST /api/v1/auth/signup
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "your_secure_password"
}
```

### 2. Login
```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "your_secure_password"
}
```

### 3. Create Note
```http
POST /api/v1/notes/create_note
Authorization: Bearer your_jwt_token
Content-Type: application/json

{
  "title": "Project Ideas",
  "content": "Build a note-taking app with AI features.",
  "tags": ["project", "ideas", "ai"]
}
```

### 4. Get AI Summary
```http
POST /api/v1/notes/summary/507f1f77bcf86cd799439011
Authorization: Bearer your_jwt_token
```

### 5. Ask Question
```http
POST /api/v1/notes/question
Authorization: Bearer your_jwt_token
Content-Type: application/json

{
  "question": "What are my project ideas?"
}
```

---

## 🛠️ Tech Stack

* **Backend Framework**: FastAPI 0.116.1
* **Database**: MongoDB with MongoEngine ODM 0.29.1
* **Authentication**: JWT with python-jose
* **Password Hashing**: bcrypt
* **AI Service**: OpenAI GPT-3.5 / GPT-4
* **Language**: Python 3.10+
* **Validation**: Pydantic 2.11.7

---

## 🔧 Key Dependencies

```
fastapi==0.116.1
mongoengine==0.29.1
pymongo==4.14.0
pydantic==2.11.7
openai==1.99.9
python-jose==3.5.0
bcrypt==3.2.2
uvicorn==0.35.0
```

---

## 🎯 Key Features

### **MongoEngine Integration**
- Object Document Mapper (ODM) for MongoDB
- Automatic validation and type safety
- Built-in indexing and query optimization
- Clean and intuitive database operations

### **Security Features**
- JWT-based authentication
- Password hashing with bcrypt
- Protected API endpoints
- Input validation with Pydantic

### **AI-Powered Features**
- Automatic note summarization
- Question-answering from stored notes
- OpenAI GPT integration
- Context-aware responses

---

## 👨‍💻 Author

Developed by **Gul Hassan**
📧 Contact: [sandymadygh@gmail.com](mailto:sandymadygh@gmail.com)

---

## 📄 License

This project is licensed under the MIT License.

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 Changelog

### Version 2.0.0
- ✅ Migrated from Motor to MongoEngine ODM
- ✅ Improved code structure with services layer
- ✅ Enhanced error handling
- ✅ Better type safety and validation
- ✅ Updated dependencies to latest versions
