from flask import Flask, request, jsonify
from flask_socketio import SocketIO, emit
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

packages = []

@app.route('/package', methods=['POST'])
def receive_package():
    data = request.json
    data['received_at'] = datetime.utcnow().isoformat()
    packages.append(data)

    socketio.emit('new_package', data)

    return jsonify({'status': 'ok'}), 200

@app.route('/history', methods=['GET'])
def get_history():
    return jsonify(packages)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000, debug=False, allow_unsafe_werkzeug=True)