from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
import numpy as np
from qiskit_finance.applications import PortfolioOptimization
from qiskit_optimization.algorithms import MinimumEigenOptimizer
from qiskit_algorithms import QAOA
from qiskit.primitives import StatevectorSampler
from qiskit_algorithms.optimizers import SPSA
from qiskit_algorithms.utils import algorithm_globals


app = FastAPI()


class OptimizationRequest(BaseModel):
    returns: List[float]
    covariances: List[List[float]]
    budget: int
    risk_factor: Optional[float] = 0.5
    seed: Optional[int] = 42


@app.post("/optimize")
async def optimize(data: OptimizationRequest):
    # Convert lists to numpy arrays
    returns_array = np.array(data.returns)
    covariances_array = np.array(data.covariances)
    risk_factor = data.risk_factor if data.risk_factor is not None else 0.5
    
    portfolio = PortfolioOptimization(
        expected_returns=returns_array,
        covariances=covariances_array,
        risk_factor=risk_factor,
        budget=data.budget,
    )
    qp = portfolio.to_quadratic_program()

    algorithm_globals.random_seed = data.seed

    # Create sampler and classical optimizer
    sampler = StatevectorSampler()
    classical_optimizer = SPSA(maxiter=100)

    qaoa = QAOA(optimizer=classical_optimizer, reps=1, sampler=sampler)
    # Type annotation to help type checker understand QAOA is a MinimumEigensolver
    optimizer = MinimumEigenOptimizer(qaoa)  # type: ignore
    result = optimizer.solve(qp)
    
    # Handle the result properly - check if x is available
    if hasattr(result, 'x') and result.x is not None:
        selection = result.x.tolist()
    else:
        # Fallback to binary variables if x is not available
        selection = [int(var) for var in result.variables_dict.values()]
    
    return {"selection": selection} 