# Quantum Approximate Optimiser

A FastAPI-based quantum portfolio optimization service using Qiskit's Quantum Approximate Optimization Algorithm (QAOA).

## Overview

This application provides a REST API for portfolio optimization using quantum computing algorithms. It leverages Qiskit's QAOA implementation to find optimal asset allocations based on expected returns, covariance matrices, and risk factors.

## Features

- **Quantum Portfolio Optimization**: Uses QAOA to solve portfolio optimization problems
- **FastAPI REST API**: Modern, fast web framework with automatic API documentation
- **Docker Support**: Containerized deployment for easy setup and scaling
- **Interactive Documentation**: Built-in Swagger UI for API testing

## Docker Setup

### Building the Docker Image

To build the Docker image locally:

```bash
docker build -t stock-optimizer:latest .
```

### Running the Container

To run the container locally:

```bash
# Run on port 8081 (maps to container port 8080)
docker run -d -p 8081:8080 --name quantum-optimizer stock-optimizer:latest
```

If port 8081 is occupied, you can use any available port:

```bash
# Example using port 9000
docker run -d -p 9000:8080 --name quantum-optimizer stock-optimizer:latest
```

### Accessing the Application

Once the container is running, you can access:

- **API Documentation**: http://localhost:8081/docs
- **OpenAPI Specification**: http://localhost:8081/openapi.json
- **Optimization Endpoint**: http://localhost:8081/optimize (POST)

### Container Management

```bash
# Check container status
docker ps | grep quantum-optimizer

# View container logs
docker logs quantum-optimizer

# Stop the container
docker stop quantum-optimizer

# Remove the container
docker rm quantum-optimizer

# Stop and remove in one command
docker rm -f quantum-optimizer
```

## API Usage

### Optimization Endpoint

**POST** `/optimize`

Request body example:

```json
{
  "returns": [0.1, 0.12, 0.14],
  "covariances": [
    [0.005, -0.010, 0.004],
    [-0.010, 0.040, -0.002],
    [0.004, -0.002, 0.023]
  ],
  "budget": 1,
  "risk_factor": 0.5,
  "seed": 42
}
```

Response example:

```json
{
  "selection": [1, 0, 1]
}
```

## Development

### Local Development (without Docker)

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
uvicorn app:app --host 0.0.0.0 --port 8080 --reload
```

### Dependencies

The application uses minimal dependencies for optimal performance:
- FastAPI: Web framework
- Pydantic: Data validation
- Uvicorn: ASGI server
- NumPy: Numerical computing
- Qiskit: Quantum computing framework
- Qiskit-algorithms: Quantum algorithms
- Qiskit-finance: Financial applications
- Qiskit-optimization: Optimization problems
