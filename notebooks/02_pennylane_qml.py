# %% [markdown]
# # Quantum Machine Learning with PennyLane
# 
# Build a simple hybrid quantum-classical neural network.

# %%
import pennylane as qml
from pennylane import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

# %% [markdown]
# ## 1. Define Quantum Device and Circuit

# %%
n_qubits = 4
n_layers = 2

dev = qml.device("default.qubit", wires=n_qubits)

@qml.qnode(dev, interface="torch")
def quantum_circuit(inputs, weights):
    qml.AngleEmbedding(inputs, wires=range(n_qubits))
    qml.BasicEntanglerLayers(weights, wires=range(n_qubits))
    return [qml.expval(qml.PauliZ(i)) for i in range(n_qubits)]

# %% [markdown]
# ## 2. Create Hybrid Model

# %%
class QuantumClassifier(nn.Module):
    def __init__(self):
        super().__init__()
        weight_shapes = {"weights": (n_layers, n_qubits)}
        self.q_layer = qml.qnn.TorchLayer(quantum_circuit, weight_shapes)
        self.classifier = nn.Linear(n_qubits, 2)
    
    def forward(self, x):
        x = self.q_layer(x)
        return self.classifier(x)

model = QuantumClassifier()

# %% [markdown]
# ## 3. Training Loop (Simplified)

# %%
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
loss_fn = nn.CrossEntropyLoss()

# Dummy data (replace with real dataset)
X = torch.randn(100, 4)
y = torch.randint(0, 2, (100,))

dataset = TensorDataset(X, y)
loader = DataLoader(dataset, batch_size=10)

for epoch in range(5):
    for batch_x, batch_y in loader:
        optimizer.zero_grad()
        output = model(batch_x)
        loss = loss_fn(output, batch_y)
        loss.backward()
        optimizer.step()
    print(f"Epoch {epoch}: Loss = {loss.item():.4f}")

# %% [markdown]
# ## 4. Evaluation

# %%
model.eval()
with torch.no_grad():
    predictions = model(X[:10])
    print("Sample predictions:", predictions.argmax(dim=1))