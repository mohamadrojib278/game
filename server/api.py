from flask import Flask, send_from_directory
from flask_socketio import SocketIO
from config import PORT
import os

app = Flask(__name__, static_folder='../web')
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/style.css')
def style():
    return send_from_directory(app.static_folder, 'style.css')

@app.route('/app.js')
def script():
    return send_from_directory(app.static_folder, 'app.js')

def start_server():
    print(f"[Web Dashboard] Running on http://127.0.0.1:{PORT}")
    socketio.run(app, host='0.0.0.0', port=PORT, use_reloader=False, log_output=False)
