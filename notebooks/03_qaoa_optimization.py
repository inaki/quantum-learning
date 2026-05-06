# %% [markdown]
# # QAOA for Optimization
# 
# Solve a simple Max-Cut problem using the Quantum Approximate Optimization Algorithm.

# %%
import pennylane as qml
from pennylane import numpy as np
import networkx as nx

# %% [markdown]
# ## 1. Define the Problem Graph

# %%
n_wires = 4
graph = nx.Graph([(0, 1), (0, 2), (1, 2), (2, 3)])
print("Graph edges:", graph.edges())

# %% [markdown]
# ## 2. QAOA Circuit

# %%
dev = qml.device("default.qubit", wires=n_wires)

@qml.qnode(dev)
def qaoa_circuit(gamma, beta):
    # Initial superposition
    for i in range(n_wires):
        qml.Hadamard(wires=i)
    
    # Problem Hamiltonian (Max-Cut)
    for edge in graph.edges():
        qml.CNOT(wires=[edge[0], edge[1]])
        qml.RZ(2 * gamma, wires=edge[1])
        qml.CNOT(wires=[edge[0], edge[1]])
    
    # Mixer Hamiltonian
    for i in range(n_wires):
        qml.RX(2 * beta, wires=i)
    
    return [qml.expval(qml.PauliZ(i)) for i in range(n_wires)]

# %% [markdown]
# ## 3. Cost Function

# %%
def cost(gamma, beta):
    expectations = qaoa_circuit(gamma, beta)
    cost_value = 0
    for edge in graph.edges():
        cost_value -= 0.5 * (1 - expectations[edge[0]] * expectations[edge[1]])
    return cost_value

# %% [markdown]
# ## 4. Optimization

# %%
gamma = np.array(0.5, requires_grad=True)
beta = np.array(0.5, requires_grad=True)

opt = qml.GradientDescentOptimizer(stepsize=0.1)

for step in range(30):
    gamma, beta = opt.step(cost, gamma, beta)
    if step % 5 == 0:
        print(f"Step {step}: cost = {cost(gamma, beta):.4f}")

print(f"\nOptimized parameters: gamma={gamma:.4f}, beta={beta:.4f}")

# %% [markdown]
# ## 5. Sample Solution

# %%
print("\nThis QAOA implementation can be extended to larger graphs and real hardware.")