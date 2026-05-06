# Quantum Computing Cheat Sheet for Engineers

## Key Concepts

| Concept          | Classical          | Quantum                          |
|------------------|--------------------|----------------------------------|
| Unit             | Bit (0/1)          | Qubit (superposition)            |
| State            | Deterministic      | Probabilistic until measured     |
| Parallelism      | Limited            | Exponential via superposition    |
| Operations       | Logic gates        | Unitary quantum gates            |

## Most Important Gates

- **H** (Hadamard) → Creates superposition
- **X** → Bit flip (quantum NOT)
- **Z** → Phase flip
- **CNOT** → Creates entanglement
- **RZ(θ)** → Phase rotation

## Common Algorithms

| Algorithm     | Speedup       | Use Case                     | NISQ Friendly? |
|---------------|---------------|------------------------------|----------------|
| Grover        | Quadratic     | Search / Optimization        | Yes            |
| Shor          | Exponential   | Factoring                    | No             |
| QAOA          | Heuristic     | Combinatorial optimization   | Yes            |
| VQE           | Heuristic     | Chemistry / Ground state     | Yes            |

## Frameworks Quick Reference

- **Qiskit** → Best for IBM hardware + general use
- **PennyLane** → Best for Quantum ML + differentiable programming
- **Cirq** → Best for Google hardware + research

## Measurement

- Always collapses superposition
- Results are probabilistic
- Run many shots (1024, 4096, etc.) and take statistics

## Current Reality (2025)

- 50–1000 noisy qubits
- Need error mitigation
- Best results from hybrid quantum-classical algorithms
- Real advantage still emerging

## Useful Commands

```python
# Qiskit
qc = QuantumCircuit(n, n)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

# PennyLane
@qml.qnode(dev)
def circuit(x):
    qml.RX(x, wires=0)
    return qml.expval(qml.PauliZ(0))
```

Keep this sheet handy while coding!