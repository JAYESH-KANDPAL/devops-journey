import json
import os
import random
from pathlib import Path

from flask import Flask, jsonify
import redis

app = Flask(__name__)

QUOTES = json.loads((Path(__file__).parent / "quotes.json").read_text())


def get_redis_client():
    host = os.getenv("REDIS_HOST", "localhost")
    port = int(os.getenv("REDIS_PORT", "6379"))
    password = os.getenv("REDIS_PASSWORD") or None
    return redis.Redis(
        host=host,
        port=port,
        password=password,
        decode_responses=True,
        socket_connect_timeout=2,
    )


@app.get("/")
def random_quote():
    return jsonify(random.choice(QUOTES))


@app.get("/health")
def health():
    return "OK"


@app.get("/visits")
def visits():
    try:
        client = get_redis_client()
        count = client.incr("visits")
        return jsonify({"visits": count})
    except redis.RedisError as exc:
        return jsonify({"error": "Redis unavailable", "details": str(exc)}), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
