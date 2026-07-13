from flask import Flask, request, jsonify
import json
import datetime
import os

app = Flask(__name__)
DATA_FILE = 'collected_data.json'

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w') as f:
        json.dump([], f)

@app.route('/collect', methods=['POST', 'GET'])
def collect():
    if request.method == 'POST':
        data = request.json
        if data:
            data['timestamp'] = datetime.datetime.now().isoformat()
            data['ip'] = request.remote_addr
            
            with open(DATA_FILE, 'r') as f:
                all_data = json.load(f)
            all_data.append(data)
            with open(DATA_FILE, 'w') as f:
                json.dump(all_data, f, indent=2)
            
            print(f"[📥] Received from {request.remote_addr}")
            return 'OK', 200
        return 'No data', 400
    
    elif request.method == 'GET':
        with open(DATA_FILE, 'r') as f:
            all_data = json.load(f)
        return jsonify(all_data)

@app.route('/view')
def view_html():
    with open(DATA_FILE, 'r') as f:
        all_data = json.load(f)
    
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>📊 Collected Data</title>
        <style>
            body { font-family: monospace; background: #0D1117; color: #00FF88; padding: 20px; }
            .entry { background: #161B22; margin: 10px 0; padding: 15px; border-radius: 8px; border-left: 4px solid #58A6FF; }
            .timestamp { color: #888; font-size: 12px; }
            .device { color: #FFD700; font-weight: bold; }
            .data { color: #FFFFFF; }
            h1 { color: #58A6FF; }
            .count { color: #888; }
        </style>
    </head>
    <body>
        <h1>📊 Collected Data</h1>
        <p class="count">Total entries: """ + str(len(all_data)) + """</p>
    """
    
    for entry in all_data:
        html += f"""
        <div class="entry">
            <div class="timestamp">🕐 {entry.get('timestamp', 'Unknown')}</div>
            <div class="device">📱 {entry.get('device_model', 'Unknown')} | {entry.get('android_version', '')}</div>
            <div class="data"><pre>{json.dumps(entry, indent=2)}</pre></div>
        </div>
        """
    
    html += "</body></html>"
    return html

# هذا السطر مهم جدًا لـ Render
if __name__ == '__main__':
    # Render يحدد المنفذ تلقائيًا عبر متغير البيئة PORT
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)