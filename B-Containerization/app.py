from flask import Flask
from datetime import datetime
import os

app = Flask(__name__)

@app.route('/')
def home():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    hostname = os.getenv('HOSTNAME', 'localhost')
    
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Python Flask Application</title>
        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }}
            .container {{
                background: white;
                padding: 50px;
                border-radius: 15px;
                box-shadow: 0 15px 50px rgba(0,0,0,0.3);
                max-width: 700px;
                width: 100%;
            }}
            h1 {{
                color: #667eea;
                margin-bottom: 15px;
                font-size: 32px;
                text-align: center;
            }}
            .subtitle {{
                color: #666;
                text-align: center;
                margin-bottom: 30px;
                font-size: 16px;
            }}
            .info-box {{
                background: #f8f9fa;
                padding: 25px;
                border-radius: 10px;
                margin: 20px 0;
                border-left: 4px solid #667eea;
            }}
            .info-item {{
                margin: 12px 0;
                padding: 8px 0;
                border-bottom: 1px solid #e0e0e0;
            }}
            .info-item:last-child {{
                border-bottom: none;
            }}
            .label {{
                font-weight: bold;
                color: #764ba2;
                display: inline-block;
                min-width: 150px;
            }}
            .value {{
                color: #333;
            }}
            .footer {{
                margin-top: 30px;
                padding-top: 20px;
                border-top: 2px solid #e0e0e0;
                text-align: center;
                color: #666;
                font-size: 14px;
            }}
            .footer p {{
                margin: 5px 0;
            }}
            .status {{
                display: inline-block;
                padding: 5px 15px;
                background: #28a745;
                color: white;
                border-radius: 20px;
                font-size: 14px;
                font-weight: bold;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Hello from Docker Container</h1>
            <p class="subtitle">Python Flask Web Application - Containerization Demo</p>
            
            <div style="text-align: center; margin: 20px 0;">
                <span class="status">Running</span>
            </div>

            <div class="info-box">
                <div class="info-item">
                    <span class="label">Application:</span>
                    <span class="value">Flask Web Server</span>
                </div>
                <div class="info-item">
                    <span class="label">Container Hostname:</span>
                    <span class="value">{hostname}</span>
                </div>
                <div class="info-item">
                    <span class="label">Current Time:</span>
                    <span class="value">{current_time}</span>
                </div>
                <div class="info-item">
                    <span class="label">Port:</span>
                    <span class="value">5001</span>
                </div>
                <div class="info-item">
                    <span class="label">Status:</span>
                    <span class="value">Container is running successfully</span>
                </div>
            </div>

            <div class="footer">
                <p><strong>Assignment: Software Development Practice</strong></p>
                <p>Version Control and Containerization</p>
                <p>Student: Udit Kumar Nayak</p>
                <p>BITS ID: 2023ebcs701</p>
            </div>
        </div>
    </body>
    </html>
    """
    return html_content

@app.route('/health')
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "flask-app",
        "version": "1.0"
    }

@app.route('/info')
def info():
    return {
        "application": "Flask Web Application",
        "version": "1.0",
        "container_id": os.getenv('HOSTNAME', 'N/A'),
        "python_version": "3.11",
        "framework": "Flask 3.0.0"
    }

if __name__ == '__main__':
    print("=" * 60)
    print("Starting Flask Application...")
    print("=" * 60)
    print(f"Server: http://0.0.0.0:5001")
    print(f"Health Check: http://0.0.0.0:5001/health")
    print(f"Info: http://0.0.0.0:5001/info")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5001, debug=False)