# Capstone Project: Quantum-Powered Search Feature for an App

## Project Goal

Build a **hybrid quantum-classical application** that demonstrates how quantum computing can be integrated into real apps.

## Recommended Project: Quantum Recipe Finder

**What it does:**
- User inputs ingredients + dietary preferences
- Backend uses Grover's algorithm (or simulation) to find matching recipes
- Returns results with quantum probability score

## Quick Start

### 1. Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### 2. Frontend
Open `frontend/index.html` in your browser.

### 3. Test the API
```bash
curl -X POST "http://localhost:8000/search" \
  -H "Content-Type: application/json" \
  -d '{"ingredients": ["pasta"], "diet": "vegan"}'
```

## Architecture

```
Frontend (HTML/JS or Mobile App)
        ↓ HTTP
FastAPI Backend
        ↓
Quantum Layer (Grover / QAOA)
        ↓
IBM Quantum (optional) or Simulator
```

## How to Make It Real Quantum

1. Replace the classical filtering in `main.py` with the Grover implementation from `notebooks/01_grovers_algorithm.ipynb`
2. Add IBM Quantum authentication
3. Return real measurement probabilities

## Deliverables

- Working backend + frontend
- Integration of at least one quantum algorithm
- Clear README explaining the quantum part
- (Optional) Run on real hardware

## Why This Project Is Valuable

- Shows you can build **hybrid systems**
- Demonstrates understanding of Grover's algorithm
- Portfolio-ready for quantum software roles
- Easy to extend (add more recipes, better UI, real quantum calls)

## Alternative Project Ideas

- QAOA for route optimization
- Quantum feature selection for ML
- Post-quantum crypto migration demo

Good luck building! This is the kind of project that stands out in job applications.