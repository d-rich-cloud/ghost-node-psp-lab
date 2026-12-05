"""GHOST-NODE lab HUD.

The page has no authentication. Flask's development server listens on every
interface at port 5000. Keep it on an isolated lab network. The project
README records the risk and a simple authentication recommendation.
"""

from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>GHOST-NODE HUD</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body {
                background-color: #000000;
                color: #00FF00;
                font-family: monospace;
                margin: 10px;
            }
            h1, h3 {
                margin: 5px 0;
            }
            hr {
                border: 0;
                border-top: 1px solid #00FF00;
                margin: 8px 0;
            }
            button {
                background-color: #001100;
                color: #00FF00;
                border: 1px solid #00FF00;
                padding: 6px 10px;
                margin: 4px 4px 0 0;
                font-family: monospace;
                font-size: 12px;
            }
        </style>
    </head>
    <body>
        <h1>GHOST-NODE HUD v1.0</h1>
        <hr>
        <h3>SYSTEM STATUS: <span style="color:white;">ONLINE (LABNET ONLY)</span></h3>
        <p>LOCATION: &lt;LAB_SITE&gt;</p>
        <p>NETWORK: &lt;LAB_SSID&gt; ACTIVE</p>
        <hr>
        <p>[Controls below are placeholders until Pi tools &amp; AI are wired in]</p>
        <button onclick="alert('Nmap scan placeholder')">RUN NMAP SCAN</button>
        <button onclick="alert('AI query placeholder')">ASK LLAMA 3.2</button>
    </body>
    </html>
    """

if __name__ == '__main__':
    # No authentication. Every interface. Do not publish this port.
    app.run(host='0.0.0.0', port=5000)
