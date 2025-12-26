from flask import Flask, send_from_directory
import os

app = Flask(__name__, static_folder='src')

@app.route('/')
def index():
    return send_from_directory('src', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('src', path)

if __name__ == '__main__':
    print("🫧 Bubble app is running on http://localhost:3000")
    print("✨ The bubble is ready to vibrate!")
    app.run(host='0.0.0.0', port=3000, debug=True)
