#!/usr/bin/env python3
"""
Run as: sudo python3 server.py
"""

from flask import Flask, render_template, jsonify
import subprocess
import os

app = Flask(__name__)

COMMANDS = {
    'power',
    'vol_up',
    'vol_down',
    'ch_up',
    'ch_down',
    'mute',
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
    'shutdown_pi'
}

IR_BINARY = os.path.join(os.path.dirname(__file__), 'ir_send')

@app.route('/')
def index():
    return app.send_static_file('remote.html')

@app.route('/send/<command>')
def send_command(command):
    if command not in COMMANDS:
        return jsonify({'status': 'error', 'message': f'Unknown command: {command}'}), 400
    if command == 'shutdown_pi':
        try:
            print("Shutting down Raspberry Pi...")
            os.system('sudo shutdown now')
            return jsonify({'status': 'ok', 'command': 'shutdown_pi'})
        except Exception as e:
            return jsonify({'status': 'error', 'message': str(e)}), 500
    if not os.path.exists(IR_BINARY):
        return jsonify({'status': 'error', 'message': 'ir_send file not found'}), 500

    try:
        result = subprocess.run(
            [IR_BINARY, command],
            capture_output=True,
            text=True,
            timeout=5 
        )

        if result.returncode == 0:
            print(f"[OK] Sent command: {command}")
            return jsonify({'status': 'ok', 'command': command})
        else:
            print(f"[ERR] Error sending '{command}': {result.stderr}")
            return jsonify({'status': 'error', 'message': result.stderr}), 500

    except subprocess.TimeoutExpired:
        return jsonify({'status': 'error', 'message': 'Timeout'}), 500
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    print("=" * 30)
    print("Tesla IR Remote Server")
    print("=" * 30)
    print(f"IR binary: {IR_BINARY}")
    print(f"Access from phone: http://<IP_PI>:8080")
    print("=" * 30)
    app.run(host='0.0.0.0', port=8080, debug=False)