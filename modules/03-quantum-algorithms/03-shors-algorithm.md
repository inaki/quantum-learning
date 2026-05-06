# Shor's Algorithm (High-Level Overview)

## The Problem

Factor large integers efficiently.

**Classical**: Best known algorithms are sub-exponential but still very slow for large numbers.
**Shor's**: Polynomial time → exponential speedup.

This is the algorithm that made quantum computing famous because it threatens RSA encryption.

## How It Works (Simplified)

1. Use quantum Fourier transform (QFT) to find the period of a function
2. From the period, you can derive the factors of the number

The key quantum part is the **Quantum Fourier Transform**, which can find periodicities exponentially faster than classical methods.

## Why It's Hard to Implement

- Requires many high-quality qubits
- Very deep circuits
- Needs full error correction (not feasible on NISQ devices yet)

## Current Status (2025)

- Small numbers have been factored on quantum hardware
- Large-scale implementation still requires fault-tolerant quantum computers
- This is why post-quantum cryptography is being standardized **now**

## Implications for App Developers

You don't need to implement Shor's algorithm. You **do** need to understand that current public-key cryptography will eventually be broken.

This is why we have the Post-Quantum Cryptography resource in this course.

## Next Steps

If you're interested in cryptography, focus on the post-quantum section. If you're interested in near-term applications, focus on Grover's, QAOA, and VQE.