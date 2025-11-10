from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('logistics.db')
    c = conn.cursor()
    
    # Create tables
    c.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS shipments (
            tracking_number TEXT PRIMARY KEY,
            status TEXT NOT NULL,
            current_location TEXT NOT NULL,
            estimated_delivery DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Insert sample tracking data
    sample_shipments = [
        ('TJ123456', 'In Transit', 'Shanghai Port', '2024-12-28'),
        ('TJ789012', 'Delivered', 'New York Warehouse', '2024-12-20'),
        ('TJ345678', 'Processing', 'Warehouse', '2024-12-30')
    ]
    
    c.executemany('''
        INSERT OR IGNORE INTO shipments 
        (tracking_number, status, current_location, estimated_delivery)
        VALUES (?, ?, ?, ?)
    ''', sample_shipments)
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/contact', methods=['POST'])
def contact():
    try:
        data = request.get_json()
        
        conn = sqlite3.connect('logistics.db')
        c = conn.cursor()
        
        c.execute('''
            INSERT INTO contacts (name, email, subject, message)
            VALUES (?, ?, ?, ?)
        ''', (data['name'], data['email'], data['subject'], data['message']))
        
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Message sent successfully!'})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/track/<tracking_number>')
def track_shipment(tracking_number):
    try:
        conn = sqlite3.connect('logistics.db')
        c = conn.cursor()
        
        c.execute('''
            SELECT tracking_number, status, current_location, estimated_delivery
            FROM shipments WHERE tracking_number = ?
        ''', (tracking_number,))
        
        result = c.fetchone()
        conn.close()
        
        if result:
            shipment = {
                'tracking_number': result[0],
                'status': result[1],
                'current_location': result[2],
                'estimated_delivery': result[3]
            }
            return jsonify({'success': True, 'shipment': shipment})
        else:
            return jsonify({'success': False, 'message': 'Tracking number not found'})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/quote', methods=['POST'])
def get_quote():
    try:
        data = request.get_json()
        # Here you would typically calculate shipping costs
        # based on weight, dimensions, destination, etc.
        
        # Mock quote calculation
        quote = {
            'estimated_cost': 1500,
            'transit_time': '7-10 days',
            'service_type': 'Standard Shipping'
        }
        
        return jsonify({'success': True, 'quote': quote})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=True)