from flask import Flask, render_template_string, redirect, request
import subprocess
import os

app = Flask(__name__)

# डैशबोर्ड का सरल डिज़ाइन
HTML_UI = '''
<!DOCTYPE html>
<html lang="hi">
<head>
    <meta charset="UTF-8">
    <title>Personal Cloud Hub</title>
    <style>
        body { background: #0a0a0a; color: #00ff00; font-family: monospace; text-align: center; padding-top: 50px; }
        .card { border: 2px solid #00ff00; padding: 20px; margin: 20px; display: inline-block; width: 250px; border-radius: 15px; background: #111; }
        button { background: #00ff00; color: black; border: none; padding: 10px 20px; font-weight: bold; cursor: pointer; border-radius: 5px; }
        h1 { text-shadow: 0 0 10px #00ff00; }
    </style>
</head>
<body>
    <h1>SYSTEM CONTROL DASHBOARD</h1>
    <div class="card">
        <h3>Cloud Terminal</h3>
        <p>Rust, C++, Java, Python Power</p>
        <form action="/start_terminal">
            <button type="submit">Open Terminal</button>
        </form>
    </div>
    <div class="card">
        <h3>Storage Hub</h3>
        <p>Google Drive & Local Storage</p>
        <button onclick="alert('Rclone integration active in terminal!')">Access Files</button>
    </div>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_UI)

@app.route('/start_terminal')
def start_terminal():
    # बैकग्राउंड में टर्मिनल शुरू करना
    subprocess.Popen(["ttyd", "-p", "7681", "bash"])
    # टर्मिनल वाले पोर्ट पर भेजना
    return redirect(f"http://{request.host.split(':')[0]}:7681")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
