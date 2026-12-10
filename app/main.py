"""API FastAPI de reference (a remplacer/completer par l'API des TP)."""
import os
import socket

from fastapi import FastAPI, HTTPException

app = FastAPI(title="API FastAPI derriere Nginx")


@app.get("/")
def root():
    return {"message": "API FastAPI operationnelle"}


@app.get("/greeting")
def greeting(name: str = "monde"):
    return {"message": f"Bonjour {name}"}


@app.get("/addition")
def addition(a: float, b: float):
    return {"result": a + b}


@app.get("/subtract")
def subtract(a: float, b: float):
    return {"result": a - b}


@app.get("/multiply")
def multiply(a: float, b: float):
    return {"result": a * b}


@app.get("/divide")
def divide(a: float, b: float):
    if b == 0:
        raise HTTPException(status_code=400, detail="Division par zero")
    return {"result": a / b}


@app.get("/whoami")
def whoami():
    """Indique quelle instance a repondu (preuve de la repartition de charge)."""
    return {"instance": os.getenv("INSTANCE_ID", socket.gethostname())}


@app.get("/health")
def health():
    return {"status": "ok"}
