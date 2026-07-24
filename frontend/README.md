# 🤖 Multi-Agent AI Customer Support Assistant

An AI-powered customer support system built using **FastAPI**, **React**, and **Google Gemini AI**. The application intelligently routes user queries to specialized agents (Billing, Technical, FAQ) and uses Gemini AI for general conversations.

---

## 🚀 Features

- 🔐 User Authentication (Signup/Login)
- 🔑 JWT Token Authentication
- 🛡 Protected Routes
- 🚪 Logout Functionality
- 🤖 Multi-Agent AI Routing
- 💳 Billing Support Agent
- 🛠 Technical Support Agent
- ❓ FAQ Agent
- 🧠 Google Gemini AI Integration
- 💬 Chat History
- 📊 Dashboard
- 🎨 Responsive React UI

---

## 🛠 Tech Stack

### Frontend
- React.js
- Vite
- Tailwind CSS
- Axios
- React Router DOM

### Backend
- FastAPI
- Python
- SQLite
- Google Gemini AI
- Passlib
- JWT (python-jose)

---

## 📂 Project Structure

```
Multi-Agent-AI-Customer-Support/
│
├── frontend/
│   ├── src/
│   ├── components/
│   ├── pages/
│   └── services/
│
├── backend/
│   ├── agents/
│   ├── auth/
│   ├── database/
│   ├── memory/
│   ├── models/
│   ├── services/
│   ├── app.py
│   └── requirements.txt
```

---

## ⚙️ Installation

### Backend

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## 🌐 API Endpoints

- POST `/signup`
- POST `/login`
- POST `/chat`
- GET `/history`
- GET `/dashboard`

---

## 📸 Screenshots

- Login Page
- Signup Page
- Dashboard
- Chat Window
- History Page

(Add screenshots here)

---

## 🔮 Future Improvements

- Voice Support
- Multi-language Support
- Admin Dashboard
- Ticket Management
- File Upload Support

---

## 👨‍💻 Author

**Aman Singh**

AI & Data Science Engineering Student
