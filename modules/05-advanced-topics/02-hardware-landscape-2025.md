# Quantum Hardware Landscape (2025)

## Major Players

### Superconducting Qubits
- **IBM** — Eagle (127 qubits), Condor (1121 qubits), Heron (up to 156 qubits)
- **Google** — Sycamore (70+ qubits), strong focus on error correction
- **Rigetti** — Ankaa (84 qubits)

### Trapped Ion
- **IonQ** — Aria (25 algorithmic qubits), Forte (36 qubits)
- **Quantinuum** — H2 (32 qubits) — currently leads in fidelity

### Neutral Atoms / Rydberg
- **QuEra** — Aquila (256 qubits)
- **Pasqal** — Strong in Europe

### Photonic
- **Xanadu** (Borealis)
- **PsiQuantum** (building million-qubit machine)

## Access Methods for Developers

| Provider       | Access Method          | Best For                     | Free Tier? |
|----------------|------------------------|------------------------------|------------|
| IBM Quantum    | Qiskit Runtime         | General purpose              | Yes        |
| Amazon Braket  | Unified SDK            | Multiple hardware types      | Credits    |
| Google         | Cirq + Cloud           | Research                     | Limited    |
| IonQ           | Via AWS / Azure        | High fidelity                | Paid       |
| Quantinuum     | Via Azure              | High fidelity                | Paid       |

## Recommendations for App Developers

1. Start with **IBM Quantum** (best documentation + free access)
2. Use **Amazon Braket** when you want to compare different hardware
3. Use **PennyLane** when doing variational/QML work

## Current Limitations (2025)

- No more than ~1000 qubits
- High error rates
- Limited qubit connectivity
- Short coherence times

This is why hybrid algorithms (QAOA, VQE) and error mitigation are so important right now.

## Future Outlook

- 2025–2027: Useful quantum advantage in specific domains
- 2028–2030: Early fault-tolerant systems
- 2030+: Broad commercial applications

## Next

[03-quantum-software-stack.md](03-quantum-software-stack.md)