# Quantum Machine Learning with PennyLane

## Building a Quantum Neural Network

```python
import pennylane as qml
from pennylane import numpy as np
import torch
import torch.nn as nn

n_qubits = 4
n_layers = 2

dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev, interface="torch")
def quantum_layer(inputs, weights):
    # Angle embedding
    qml.AngleEmbedding(inputs, wires=range(n_qubits))
    
    # Variational layers
    qml.BasicEntanglerLayers(weights, wires=range(n_qubits))
    
    # Return expectation values
    return [qml.expval(qml.PauliZ(i)) for i in range(n_qubits)]

class QuantumNeuralNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        self.q_layer = qml.qnn.TorchLayer(
            quantum_layer, 
            weight_shapes={"weights": (n_layers, n_qubits)}
        )
        self.classical = nn.Linear(n_qubits, 2)
    
    def forward(self, x):
        x = self.q_layer(x)
        return self.classical(x)
```

## Training the Model

```python
model = QuantumNeuralNetwork()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
loss_fn = nn.CrossEntropyLoss()

# Training loop (simplified)
for epoch in range(100):
    optimizer.zero_grad()
    output = model(X_train)
    loss = loss_fn(output, y_train)
    loss.backward()
    optimizer.step()
```

## Real-World Potential

While quantum advantage in ML is still an active research area, hybrid models are promising for:
- Small datasets
- Kernel methods
- Feature maps that are hard to compute classically

## Resources

- PennyLane QML tutorials: https://pennylane.ai/qml
- "Quantum Machine Learning" course by Xanadu (free)

This is currently one of the most exciting areas for developers to explore.