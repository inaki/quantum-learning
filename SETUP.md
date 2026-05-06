# Setup Guide

This guide will help you get the Quantum Learning Course running quickly.

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/quantum-learning.git
cd quantum-learning
```

## 2. Create Virtual Environment

```bash
python -m venv quantum-env
source quantum-env/bin/activate        # macOS/Linux
# quantum-env\Scripts\activate         # Windows
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Verify Installation

```bash
python -c "import qiskit; import pennylane; print('Everything installed correctly!')"
```

## 5. Run the Notebooks

### Option A: Jupyter Notebook
```bash
jupyter notebook notebooks/
```

### Option B: VS Code
Open the `notebooks/` folder in VS Code and run the `.ipynb` files.

## 6. Run the Capstone Project

### Backend
```bash
cd projects/grovers-search-app/backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend
Open `projects/grovers-search-app/frontend/index.html` in your browser.

The frontend will call the local API at `http://localhost:8000`.

## 7. Get IBM Quantum Access (Optional but Recommended)

1. Create a free account at https://quantum-computing.ibm.com/
2. Copy your API token
3. In Python:

```python
from qiskit_ibm_runtime import QiskitRuntimeService
QiskitRuntimeService.save_account(token="YOUR_TOKEN")
```

## Troubleshooting

- **Qiskit import errors**: Make sure you're using Python 3.9+
- **PennyLane + Torch issues**: Install `torch` first, then `pennylane`
- **Jupyter not found**: Run `pip install jupyter`

## Next Steps

After setup, start with:
1. `notebooks/01_grovers_algorithm.ipynb`
2. Module 1 in `modules/01-fundamentals/`
3. The Grover's Recipe Finder project

Happy quantum learning!