"""Minimal Flask API wrapping the calculator — this is what actually gets deployed."""
from flask import Flask, jsonify, request

from app.calculator import add, divide, multiply, subtract

app = Flask(__name__)


@app.get("/health")
def health():
    # Deploy pipelines almost always ping an endpoint like this to confirm
    # the new version is actually up before routing traffic to it.
    return jsonify(status="ok"), 200


@app.post("/calculate")
def calculate():
    data = request.get_json(force=True)
    op, a, b = data["op"], data["a"], data["b"]

    ops = {"add": add, "subtract": subtract, "multiply": multiply, "divide": divide}
    if op not in ops:
        return jsonify(error=f"unknown op '{op}'"), 400

    try:
        result = ops[op](a, b)
    except ValueError as e:
        return jsonify(error=str(e)), 400

    return jsonify(result=result), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
