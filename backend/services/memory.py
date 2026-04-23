import redis
import json
from backend.config import REDIS_HOST, REDIS_PORT

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)


def get_history(user_id):
    data = r.get(user_id)
    return json.loads(data) if data else []


def save_message(user_id, role, content):
    history = get_history(user_id)
    history.append({"role": role, "content": content})
    r.set(user_id, json.dumps(history))