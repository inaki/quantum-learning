# Quantum Learning Course for Software Engineers

A **practical, code-first** introduction to quantum computing designed specifically for software engineers and app developers who want to get ahead of the curve.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-orange.svg)](https://jupyter.org/)

## Why This Course?

Quantum computing is moving from research labs to real applications. Companies like IBM, Google, Microsoft, IonQ, and many startups are actively hiring engineers who can build quantum software.

This course is different because it focuses on:

- **Code over physics** — Learn through runnable examples, not heavy theory
- **App developer perspective** — Special attention to post-quantum cryptography, hybrid apps, and calling quantum as a service
- **Practical & current** — Covers real 2025 hardware, NISQ limitations, and near-term algorithms (Grover, QAOA, VQE)
- **Hands-on projects** — Build real hybrid quantum-classical applications

## What Makes This Course Special

- 8 well-structured modules with clear learning paths
- 3 interactive Jupyter notebooks (Grover, PennyLane QML, QAOA)
- Full-stack capstone project (FastAPI + frontend) you can run today
- Strong focus on **app developers** (mobile/web/backend)
- Post-quantum cryptography guidance (what you should do *now*)
- Industry use cases and career roadmap

## Who This Course Is For

- Software engineers with 2+ years of experience
- App developers (mobile, web, backend) curious about quantum's impact
- Python developers who want to learn quantum programming
- Engineers preparing for roles in quantum software, algorithms, or hybrid systems

**Prerequisites**: Python + basic familiarity with linear algebra and probability (we'll fill in the gaps).

## Quick Start

```bash
# Clone the repo
git clone https://github.com/your-username/quantum-learning.git
cd quantum-learning

# Setup environment
python -m venv quantum-env
source quantum-env/bin/activate
pip install -r requirements.txt

# Start with the first notebook
jupyter notebook notebooks/01_grovers_algorithm.ipynb
```

See the full [Setup Guide](SETUP.md) for detailed instructions.

## Course Structure

| Module | Focus | Highlights |
|--------|-------|----------|
| 1. Fundamentals | Qubits, superposition, entanglement | App developer perspective |
| 2. Quantum Circuits | Gates, visualization, design | Hands-on with Qiskit |
| 3. Algorithms | Grover, QAOA, VQE, Shor overview | Real code examples |
| 4. Programming | Qiskit + PennyLane | Full notebooks included |
| 5. Advanced Topics | Error mitigation, hardware | 2025 landscape |
| 6. Industry Applications | Finance, logistics, chemistry | Real company use cases |
| 7. Projects | Capstone ideas | Grover Recipe Finder project |
| 8. Conclusion | Career paths & next steps | Resources & specialization |

**Bonus Materials**
- `notebooks/` — 3 ready-to-run Jupyter notebooks
- `projects/grovers-search-app/` — Complete hybrid quantum app (backend + frontend)

## Capstone Project

The included **Quantum Recipe Finder** project demonstrates how to integrate quantum computing into a real application:

- FastAPI backend with quantum search logic
- Simple web frontend
- Easy path to replace simulation with real IBM Quantum hardware

This project is excellent portfolio material for quantum software roles.

## Learning Path

- **Weeks 1–2**: Modules 1–2 (Foundations)
- **Weeks 3–4**: Modules 3–4 (Algorithms + Programming)
- **Weeks 5–6**: Modules 5–6 (Advanced + Industry)
- **Weeks 7–8**: Capstone project + Notebooks

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- IBM Quantum, Google Quantum AI, Xanadu (PennyLane), and the broader quantum open-source community
- All the researchers and engineers making quantum computing accessible

---

**Ready to start?** Open the [Setup Guide](SETUP.md) or jump into [Module 1](modules/01-fundamentals/).

*Last updated: May 2025 • Version 0.3.0*