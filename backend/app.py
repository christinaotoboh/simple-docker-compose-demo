from flask import Flask, jsonify
from flask_cors import CORS
import redis
import os

app = Flask(__name__)
CORS(app)  # Allow frontend to connect

# Connect to Redis
redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)

@app.route('/counter', methods=['GET'])
def get_counter():
    count = redis_client.get('counter')
    if count is None:
        count = 0
    return jsonify({'count': int(count)})

@app.route('/increment', methods=['POST'])
def increment():
    count = redis_client.incr('counter')
    return jsonify({'count': count})

@app.route('/decrement', methods=['POST'])
def decrement():
    count = redis_client.decr('counter')
    return jsonify({'count': count})

@app.route('/reset', methods=['POST'])
def reset():
    redis_client.set('counter', 0)
    return jsonify({'count': 0})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)