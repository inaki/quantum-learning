# Introduction to PennyLane

PennyLane (by Xanadu) is one of the best frameworks for **Quantum Machine Learning** and differentiable quantum programming.

## Why PennyLane?

- Excellent integration with PyTorch, TensorFlow, and JAX
- Designed for variational algorithms and QML
- Very clean API for hybrid quantum-classical models
- Strong focus on quantum machine learning

## Installation

```bash
pip install pennylane pennylane-qiskit
```

## Your First PennyLane Circuit

```python
import pennylane as qml
from pennylane import numpy as np

dev = qml.device("default.qubit", wires=2)

@qml.qnode(dev)
def circuit(x):
    qml.RX(x, wires=0)
    qml.CNOT(wires=[0, 1])
    return qml.expval(qml.PauliZ(0))

# Run it
result = circuit(0.5)
print(result)
```

## Key Concepts

- **`@qml.qnode`**: Decorator that turns a function into a quantum circuit
- **Differentiability**: You can take gradients of quantum circuits
- **Hybrid models**: Combine quantum layers with classical neural networks

## Simple Quantum Classifier Example

```python
import pennylane as qml
import torch

dev = qml.device("default.qubit", wires=2)

@qml.qnode(dev, interface="torch")
def qnode(inputs, weights):
    qml.AngleEmbedding(inputs, wires=range(2))
    qml.BasicEntanglerLayers(weights, wires=range(2))
    return [qml.expval(qml.PauliZ(i)) for i in range(2)]

# This can now be used inside a PyTorch model!
```

## When to Use PennyLane vs Qiskit

| Use Case                    | Recommended Framework |
|----------------------------|-----------------------|
| Running on IBM hardware    | Qiskit                |
| Quantum Machine Learning   | **PennyLane**         |
| Research & custom hardware | Cirq or PennyLane     |
| Variational algorithms     | **PennyLane**         |
| General quantum programming| Qiskit                |

## Next

We'll build a simple Quantum Neural Network and a hybrid model.