# Deriv Insight Pro 🚀  
[![Render Deploy](https://img.shields.io/badge/Backend-Render-blue?logo=render)](https://render.com)
[![Vercel Deploy](https://img.shields.io/badge/Frontend-Vercel-black?logo=vercel)](https://vercel.com)
[![Build Status](https://img.shields.io/badge/build-passing-brightgreen)](https://github.com/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-orange)]()
[![Python](https://img.shields.io/badge/python-3.10+-blue?logo=python)]()
[![React](https://img.shields.io/badge/react-18.2+-blue?logo=react)]()

# Deriv Insight Pro 🚀

Advanced Deriv market analysis platform for even/odd, rise/fall, over/under, and volatility index insights.

## 🌟 Features
- Live & mock market modes (switchable)
- Real-time charts and statistics
- Even/Odd, Rise/Fall, Over/Under market insights
- Responsive modern UI with analytics cards
- One-click deploy for backend & frontend

---

## 🚀 One-Click Deploy

### 🖥 Backend (FastAPI on Render)
[![Deploy Backend to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

### 🌐 Frontend (React/Vite on Vercel)
[![Deploy Frontend to Vercel](https://vercel.com/button)](https://vercel.com/new)

---

## ⚙️ Setup Guide

### 1. Backend (FastAPI)
```
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
**Environment Variables:**
```
DATA_MODE=mock
DERIV_TOKEN=your_deriv_api_token_here
```

### 2. Frontend (React + Vite)
```
cd frontend
npm install
npm run dev
```
**Environment Variables:**
```
VITE_API_BASE=https://derivinsight-api.onrender.com
VITE_API_WS=wss://derivinsight-api.onrender.com
```

---

## 🌐 Example URLs
- Backend → https://derivinsight-api.onrender.com
- Frontend → https://derivinsight-pro.vercel.app

---

© 2025 Deriv Insight Pro — Market Intelligence for Smarter Trading.
