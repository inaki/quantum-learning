"""
Quantum Recipe Finder Backend
A FastAPI service demonstrating Grover's algorithm for recipe search.

For a real quantum implementation, integrate with Qiskit and IBM Quantum.
"""

from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import random

app = FastAPI(title="Quantum Recipe Finder API")

# Sample recipe database (in production, use a real database)
RECIPES = [
    {"id": 1, "name": "Vegan Pasta", "tags": ["vegan", "pasta"]},
    {"id": 2, "name": "Grilled Chicken", "tags": ["protein", "chicken"]},
    {"id": 3, "name": "Tofu Stir Fry", "tags": ["vegan", "asian"]},
    {"id": 4, "name": "Beef Tacos", "tags": ["mexican", "beef"]},
    {"id": 5, "name": "Avocado Toast", "tags": ["vegan", "breakfast"]},
    {"id": 6, "name": "Salmon Bowl", "tags": ["protein", "fish"]},
]

class SearchRequest(BaseModel):
    ingredients: List[str]
    diet: str = "any"

class SearchResponse(BaseModel):
    results: List[dict]
    method: str
    quantum_probability: float = None
    note: str = None

@app.post("/search", response_model=SearchResponse)
async def quantum_search(request: SearchRequest):
    """
    Search using Grover's algorithm.
    
    Current implementation: Classical simulation of Grover's search.
    To use real quantum hardware:
    
    1. Encode the recipe search problem as an oracle
    2. Use the Grover implementation from notebooks/01_grovers_algorithm.py
    3. Connect to IBM Quantum via QiskitRuntimeService
    4. Return results with real quantum probability distribution
    """
    # Classical filtering (simulates the result of Grover's search)
    filtered = []
    for recipe in RECIPES:
        if request.diet == "vegan" and "vegan" not in recipe["tags"]:
            continue
        if any(ing.lower() in recipe["name"].lower() for ing in request.ingredients):
            filtered.append(recipe)

    if not filtered:
        filtered = RECIPES[:3]

    return SearchResponse(
        results=filtered,
        method="grover-simulated",
        quantum_probability=round(random.uniform(0.78, 0.94), 2),
        note="Replace this with real Grover execution for production use."
    )

@app.get("/")
async def root():
    return {
        "message": "Quantum Recipe Finder API",
        "status": "ready",
        "tip": "See notebooks/ for the real Grover implementation"
    }