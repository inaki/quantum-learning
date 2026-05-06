# Quantum Computing for App Developers

## Why Should App Developers Care About Quantum?

As an app developer, you might think quantum computing is only for researchers or backend engineers. However, quantum will impact applications in several concrete ways in the coming years:

### 1. Post-Quantum Cryptography (Most Urgent)

Current encryption (RSA, ECC) used in every app will eventually be broken by quantum computers (Shor's algorithm).

**What you need to do now:**
- Start migrating sensitive apps to **post-quantum cryptography** (NIST standards)
- Libraries like `liboqs`, `cirq` (Google), and `oqsprovider` for OpenSSL are emerging
- Mobile apps handling authentication, payments, or health data are especially exposed

### 2. Quantum as a Service (Cloud APIs)

You don't need to own a quantum computer. Major cloud providers expose quantum via APIs:

- IBM Quantum (Qiskit Runtime)
- Amazon Braket
- Microsoft Azure Quantum
- Google Cloud Quantum

As an app developer, you can call quantum solvers for optimization problems the same way you call an ML API today.

### 3. Hybrid Quantum-Classical Apps

Future apps will likely be hybrid:
- Classical frontend + backend
- Quantum service for specific hard subproblems (routing, scheduling, recommendation, portfolio optimization)

### 4. Quantum Machine Learning

Techniques like Quantum Support Vector Machines or Quantum Neural Networks may offer advantages for certain types of data. PennyLane makes this surprisingly accessible.

## Practical Steps for App Developers

1. **Learn the basics** (this course) — focus on intuition over math
2. **Understand post-quantum crypto** — start with NIST recommendations
3. **Experiment with cloud quantum APIs** — treat them like any other microservice
4. **Identify optimization problems** in your apps that could benefit from quantum

## Example: Using Quantum from a Mobile App (Conceptual)

```python
# Backend service (FastAPI / Node)
from qiskit_ibm_runtime import QiskitRuntimeService

def optimize_delivery_route(locations):
    # Call quantum optimization (QAOA)
    result = quantum_service.run_qaoa(locations)
    return result
```

Your mobile app just calls this endpoint like any other API.

## Mindset Shift

Stop thinking: *"I need to understand quantum mechanics"*

Start thinking: *"Quantum is a new type of compute resource I can call from my app when classical methods are too slow."*

## Next Steps

Continue with the rest of Module 1 and then jump into Module 4 (Programming Quantum) where we'll actually call quantum computers from code.