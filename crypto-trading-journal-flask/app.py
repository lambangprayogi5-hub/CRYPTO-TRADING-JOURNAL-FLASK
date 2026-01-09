from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

# File untuk menyimpan data trades
DATA_FILE = 'trades.json'

# Fungsi untuk load trades dari file
def load_trades():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

# Fungsi untuk save trades ke file
def save_trades(trades):
    with open(DATA_FILE, 'w') as f:
        json.dump(trades, f, indent=2)

# Route utama - halaman home
@app.route('/')
def index():
    return render_template('index.html')

# API untuk get semua trades
@app.route('/api/trades', methods=['GET'])
def get_trades():
    trades = load_trades()
    return jsonify(trades)

# API untuk add trade baru
@app.route('/api/trades', methods=['POST'])
def add_trade():
    trade = request.json
    trade['id'] = int(datetime.now().timestamp() * 1000)
    
    trades = load_trades()
    trades.append(trade)
    save_trades(trades)
    
    return jsonify(trade), 201

# API untuk delete trade
@app.route('/api/trades/<int:trade_id>', methods=['DELETE'])
def delete_trade(trade_id):
    trades = load_trades()
    trades = [t for t in trades if t['id'] != trade_id]
    save_trades(trades)
    
    return jsonify({'success': True})

# API untuk update trade
@app.route('/api/trades/<int:trade_id>', methods=['PUT'])
def update_trade(trade_id):
    updated_trade = request.json
    trades = load_trades()
    
    for i, trade in enumerate(trades):
        if trade['id'] == trade_id:
            trades[i] = updated_trade
            break
    
    save_trades(trades)
    return jsonify(updated_trade)

if __name__ == '__main__':
    # Buat sample data jika belum ada
    if not os.path.exists(DATA_FILE):
        sample_trades = [
            {
                'id': int(datetime.now().timestamp() * 1000),
                'pair': 'BTC/USDT',
                'side': 'LONG',
                'entryPrice': 42000,
                'exitPrice': 43500,
                'positionSize': 1000,
                'leverage': 2,
                'entryDate': '2025-01-01',
                'exitDate': '2025-01-02',
                'fees': 2.5,
                'notes': 'Breakout dari resistance',
                'setup': 'Breakout'
            }
        ]
        save_trades(sample_trades)
    
    print("🚀 Server running at http://localhost:5000")
    print("📊 Crypto Trading Journal")
    print("Press CTRL+C to quit")
    app.run(debug=True, port=5000)