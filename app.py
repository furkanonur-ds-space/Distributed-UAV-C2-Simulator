from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import random

app = Flask(__name__)
app.config['SECRET_KEY'] = 'v1_secret_key'
socketio = SocketIO(app, cors_allowed_origins='*')

# Global Variables
IS_JAMMED = False

# --- ROUTES ---
@app.route('/')
def index(): return "<h1>C2 SYSTEM V1 ONLINE</h1>"
@app.route('/gcs')
def gcs(): return render_template('gcs.html')
@app.route('/drone')
def drone(): return render_template('drone.html')
@app.route('/jammer')
def jammer(): return render_template('jammer.html')

# --- SOCKET EVENTS ---

# 1. JAMMER LOGIC
@socketio.on('toggle_jammer')
def handle_jammer(data):
    global IS_JAMMED
    IS_JAMMED = data['active']
    print(f"⚠️ JAMMER STATUS: {IS_JAMMED}")
    emit('jammer_status', {'active': IS_JAMMED}, broadcast=True)

# 2. DRONE COMMANDS (Animation Triggers)
@socketio.on('send_command')
def handle_command(data):
    """
    Relays commands like 'START_ENGINE' from GCS to Drone.
    """
    print(f"COMMAND RECEIVED: {data['action']}")
    emit('receive_command', data, broadcast=True)

# 3. TELEMETRY RELAY (With Hardcoded Jamming)
@socketio.on('telemetry_from_drone')
def handle_telemetry(data):
    global IS_JAMMED
    
    if IS_JAMMED:
        # Hardcoded interference
        corrupted_data = {
            'battery': 999, 
            'altitude': -500
        }
        emit('update_telemetry', corrupted_data, broadcast=True)
    else:
        emit('update_telemetry', data, broadcast=True)

# 4. VIDEO RELAY
@socketio.on('video_frame')
def handle_video(data_image):
    global IS_JAMMED
    if not IS_JAMMED:
        emit('update_video_feed', data_image, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)