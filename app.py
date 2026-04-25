from flask import Flask, render_template_string
import os

app = Flask(__name__)

@app.route('/')
def index():
    html = """
    <!DOCTYPE html>
    <html lang="hi">
    <head>
        <meta charset="UTF-8">
        <title>🛡️ JANKALYAN SECURITY | GLOBAL SYSTEM</title>
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Syncopate:wght@700&family=Rajdhani:wght@600&display=swap');
            body { background: #001a00; color: #00ff41; font-family: 'Rajdhani', sans-serif; margin: 0; padding: 40px; }
            
            .security-frame {
                border: 3px double #00ff41; padding: 40px; border-radius: 20px;
                background: rgba(0, 255, 65, 0.05); box-shadow: 0 0 30px #00ff41;
            }
            
            .wisdom-label { font-family: 'Syncopate'; font-size: 1.5em; text-align: center; letter-spacing: 10px; }
            .badge { display: inline-block; padding: 5px 15px; background: #00ff41; color: #000; font-weight: bold; border-radius: 5px; }
        </style>
    </head>
    <body>
        <div class="security-frame">
            <h1 class="wisdom-label">SWAJAGRUK SYSTEM</h1>
            <hr style="border:0.5px solid #00ff41;">
            <div style="margin-top:30px;">
                <p><span class="badge">JANHIT</span> System Settings: <b>PROTECTED</b></p>
                <p><span class="badge">JANKALYAN</span> Data Flow: <b>SECURE</b></p>
                <p><span class="badge">SECURITY</span> Awareness Level: <b>MAX_LIMIT</b></p>
            </div>
            <p style="text-align:center; color:#fff; font-size:0.8em; margin-top:50px;">"Duniya ka gyan, hamari suraksha."</p>
        </div>
        <script>setTimeout(() => { location.reload(); }, 8000);</script>
    </body>
    </html>
    """
    return render_template_string(html)

if __name__ == '__main__':
    os.system("fuser -k 5000/tcp")
    app.run(host='0.0.0.0', port=5000)
