from flask import Flask
import os
app = Flask(__name__)

devices = [
    {"name": "R1", "type": "router", "ip": "10.0.0.1"},
    {"name": "F1", "type": "firewall", "ip": "10.0.0.2"},
    {"name": "S1", "type": "switch", "ip": "10.0.0.3"}
]


@app.route("/")
def hello():
    return "Hello, World,benyamin!"


@app.route("/devices")
def get_devices():
    return {"devices": devices}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(
        os.environ.get("PORT", 5000)), debug=False)
