from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head><title>ForgeAI OS</title></head>
        <body style="font-family:sans-serif;text-align:center;padding:50px;background:#0a0a0a;color:white;">
            <h1>🚀 ForgeAI OS</h1>
            <h2>Build Apps with AI. Russia + US Ready</h2>
            <p>Sanctions-proof AI App Builder. Powered by DeepSeek.</p>
            <br>
            <input style="padding:10px;width:300px;" placeholder="Enter your email for early access"/>
            <button style="padding:10px;background:#00ff88;color:black;border:none;">Join Waitlist</button>
            <br><br>
            <p>Built in Lahore 🇵🇰 | Backed by i2i Ventures</p>
        </body>
    </html>
    """