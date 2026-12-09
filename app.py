import socket
from flask import Flask, jsonify, send_from_directory
from datetime import datetime

app = Flask(__name__)

def get_local_ip():
    # Connect to a dummy address to determine the internal IP
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/info')
def get_info():
    return jsonify({
        'hostname': socket.gethostname(),
        'ip': get_local_ip()
    })

@app.route('/api/time')
def get_server_time():
    return jsonify({'time': datetime.now().strftime('%H:%M:%S')})

@app.route('/<path:path>')
def serve_files(path):
    return send_from_directory('.', path)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)