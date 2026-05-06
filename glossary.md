# Quantum Computing Glossary for Engineers

## Core Concepts

- **Qubit**: Quantum bit. Can be in superposition of |0⟩ and |1⟩.
- **Superposition**: A quantum state that is a linear combination of basis states.
- **Entanglement**: Quantum correlation where the state of one qubit cannot be described independently of another.
- **Measurement**: The act of observing a qubit, which collapses its superposition.
- **Quantum Gate**: Reversible operation on qubits (unitary matrix).
- **Quantum Circuit**: Sequence of quantum gates applied to qubits.
- **NISQ**: Noisy Intermediate-Scale Quantum — current era of quantum computers (50-1000 qubits, noisy).

## Notation

- **|ψ⟩** (ket): Column vector representing a quantum state.
- **⟨ψ|** (bra): Row vector, conjugate transpose of ket.
- **⟨φ|ψ⟩**: Inner product (probability amplitude).

## Algorithms & Techniques

- **Grover's Algorithm**: Quantum search with quadratic speedup.
- **Shor's Algorithm**: Polynomial-time factoring (threat to RSA).
- **QAOA**: Quantum Approximate Optimization Algorithm.
- **VQE**: Variational Quantum Eigensolver (chemistry & optimization).
- **QFT**: Quantum Fourier Transform.

## Hardware Terms

- **Transmon**: Superconducting qubit type (IBM, Google).
- **Trapped Ion**: Another qubit technology (IonQ, Quantinuum).
- **Cryogenic**: Extremely low temperature required for superconducting qubits (~15 millikelvin).

## Frameworks

- **Qiskit**: IBM's open-source quantum SDK.
- **Cirq**: Google's quantum framework.
- **PennyLane**: Differentiable quantum programming (great for QML).
- **Q#**: Microsoft's quantum language.