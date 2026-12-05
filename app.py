from datetime import datetime
from zoneinfo import ZoneInfo
from flask import Flask, jsonify, request

app = Flask(__name__)
JST = ZoneInfo("Asia/Tokyo")

def to_4bit(n):
    # [1の位bit, 2の位bit, 4の位bit, 8の位bit]
    return [(n >> i) & 1 for i in range(4)]

@app.route("/", methods=["GET", "POST"])
@app.route("/clock", methods=["GET", "POST"])
def clock():
    now = datetime.now(JST)
    h1, h2 = divmod(now.hour, 10)
    m1, m2 = divmod(now.minute, 10)
    s1, s2 = divmod(now.second, 10)

    payload = {
        "hour": now.hour,
        "minute": now.minute,
        "second": now.second,
        "formatted": now.strftime("%H:%M:%S"),
        "h1_bits": to_4bit(h1),
        "h2_bits": to_4bit(h2),
        "m1_bits": to_4bit(m1),
        "m2_bits": to_4bit(m2),
        "s1_bits": to_4bit(s1),
        "s2_bits": to_4bit(s2),
    }
    return jsonify(payload)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
