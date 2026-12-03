import json, logging, os
import pymysql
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

def get_db():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "6033")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        database=os.getenv("DB_NAME"),
        connect_timeout=5,
    )

@app.route("/")
def index():
    return f"Hello from {SERVER_ID}\n"

@app.route("/dbtest")
def dbtest():
    try:
        conn = get_db()
        with conn.cursor() as cur:
            cur.execute("SELECT 1")
            cur.fetchone()
        conn.close()
        return "DB OK\n"
    except Exception as e:
        app.logger.error(f"db_error type={type(e).__name__}")
        return "DB ERROR\n", 503

@app.route("/login", methods=["POST"])
def login():
    user = request.form.get("username", "")
    app.logger.warning(f"login_failed user={user} ip={request.headers.get('X-Real-IP', request.remote_addr)}")
    return "Invalid credentials\n", 401
