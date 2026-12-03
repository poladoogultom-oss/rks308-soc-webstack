import json, logging, os
from flask import Flask, request

app = Flask(__name__)
SERVER_ID = os.getenv("SERVER_ID", "web1")

class JsonFormatter(logging.Formatter):
    def format(self, r):
        return json.dumps({"time": self.formatTime(r), "level": r.levelname,
                           "server": SERVER_ID, "msg": r.getMessage()})

h = logging.FileHandler("/logs/app.log")
h.setFormatter(JsonFormatter())
app.logger.addHandler(h)
app.logger.setLevel(logging.INFO)

@app.route("/")
def index():
    return f"Hello from {SERVER_ID}\n"

@app.route("/login", methods=["POST"])
def login():
    user = request.form.get("username", "")
    app.logger.warning(f"login_failed user={user} ip={request.headers.get('X-Real-IP', request.remote_addr)}")
    return "Invalid credentials\n", 401
