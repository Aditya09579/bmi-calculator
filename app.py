from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

class BMIAPI:
    def __init__(self):
        self.history_file = "bmi_history.json"
        self.history = self.load_history()
    
    def load_history(self):
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_history(self):
        with open(self.history_file, 'w') as f:
            json.dump(self.history, f, indent=2)
    
    def calculate_bmi(self, weight, height):
        bmi = weight / ((height / 100) ** 2)
        return bmi, self.get_category(bmi)
    
    def get_category(self, bmi):
        if bmi < 18.5:
            return "Underweight", "Consider consulting a nutritionist for healthy weight gain strategies."
        elif bmi < 25:
            return "Normal Weight", "Excellent! Maintain your healthy lifestyle with balanced diet and exercise."
        elif bmi < 30:
            return "Overweight", "Regular exercise and dietary adjustments can help reach a healthier weight."
        else:
            return "Obese", "Consider consulting a healthcare provider for personalized weight management advice."

bmi_api = BMIAPI()

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>BMI Calculator - Professional API</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            .container {
                max-width: 1000px;
                margin: 0 auto;
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
                overflow: hidden;
            }
            header {
                background: linear-gradient(135deg, #2c3e50, #3498db);
                color: white;
                text-align: center;
                padding: 40px 20px;
            }
            header h1 {
                font-size: 2.5rem;
                margin-bottom: 10px;
            }
            .main-content {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 30px;
                padding: 40px;
            }
            .api-section, .demo-section {
                background: #f8f9fa;
                padding: 30px;
                border-radius: 15px;
                border: 2px solid #e9ecef;
            }
            h2 {
                color: #2c3e50;
                margin-bottom: 20px;
                font-size: 1.5rem;
            }
            .endpoint {
                background: white;
                padding: 20px;
                border-radius: 10px;
                margin-bottom: 15px;
                border-left: 4px solid #3498db;
            }
            .endpoint h3 {
                color: #2c3e50;
                margin-bottom: 10px;
            }
            .method {
                display: inline-block;
                background: #3498db;
                color: white;
                padding: 4px 12px;
                border-radius: 4px;
                font-size: 0.9rem;
                margin-right: 10px;
            }
            .method.get { background: #28a745; }
            .method.post { background: #ffc107; color: #000; }
            .method.delete { background: #dc3545; }
            code {
                background: #2c3e50;
                color: white;
                padding: 10px;
                border-radius: 5px;
                display: block;
                margin: 10px 0;
                font-family: 'Courier New', monospace;
            }
            .input-group {
                margin-bottom: 15px;
            }
            .input-group label {
                display: block;
                margin-bottom: 5px;
                font-weight: 600;
                color: #495057;
            }
            .input-group input {
                width: 100%;
                padding: 12px;
                border: 2px solid #dee2e6;
                border-radius: 8px;
                font-size: 1rem;
            }
            button {
                padding: 12px 25px;
                background: #3498db;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 1rem;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.3s ease;
            }
            button:hover {
                background: #2980b9;
                transform: translateY(-2px);
            }
            .result {
                background: white;
                padding: 20px;
                border-radius: 10px;
                margin-top: 20px;
                border: 2px solid #e9ecef;
            }
            .bmi-value {
                font-size: 2rem;
                font-weight: 700;
                color: #3498db;
                margin-bottom: 10px;
            }
            .bmi-category {
                font-size: 1.2rem;
                font-weight: 600;
                padding: 8px 15px;
                border-radius: 20px;
                display: inline-block;
                margin-bottom: 10px;
            }
            .underweight { background: #d4edda; color: #155724; }
            .normal { background: #d1ecf1; color: #0c5460; }
            .overweight { background: #fff3cd; color: #856404; }
            .obese { background: #f8d7da; color: #721c24; }
            .history-item {
                background: white;
                padding: 15px;
                border-radius: 8px;
                margin-bottom: 10px;
                border-left: 4px solid #28a745;
            }
            footer {
                background: #2c3e50;
                color: white;
                text-align: center;
                padding: 20px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>🏥 BMI Calculator API</h1>
                <p>Professional REST API with Interactive Demo</p>
            </header>

            <div class="main-content">
                <!-- API Documentation Section -->
                <div class="api-section">
                    <h2>📡 API Documentation</h2>
                    
                    <div class="endpoint">
                        <span class="method post">POST</span>
                        <h3>/calculate</h3>
                        <p><strong>Calculate BMI</strong> - Send weight and height to calculate BMI</p>
                        <code>
{<br>
  "weight": 70,<br>
  "height": 175<br>
}
                        </code>
                    </div>

                    <div class="endpoint">
                        <span class="method get">GET</span>
                        <h3>/history</h3>
                        <p><strong>Get BMI History</strong> - Retrieve all saved BMI calculations</p>
                        <code>GET /history</code>
                    </div>

                    <div class="endpoint">
                        <span class="method post">POST</span>
                        <h3>/save</h3>
                        <p><strong>Save to History</strong> - Save current BMI calculation</p>
                        <code>
{<br>
  "bmi": 22.9,<br>
  "weight": 70,<br>
  "height": 175,<br>
  "category": "Normal Weight"<br>
}
                        </code>
                    </div>

                    <div class="endpoint">
                        <span class="method delete">DELETE</span>
                        <h3>/history</h3>
                        <p><strong>Clear History</strong> - Delete all BMI history</p>
                        <code>DELETE /history</code>
                    </div>
                </div>

                <!-- Interactive Demo Section -->
                <div class="demo-section">
                    <h2>🧪 Interactive Demo</h2>
                    
                    <div class="input-group">
                        <label for="weight">Weight (kg):</label>
                        <input type="number" id="weight" placeholder="Enter weight in kg" min="20" max="300">
                    </div>
                    
                    <div class="input-group">
                        <label for="height">Height (cm):</label>
                        <input type="number" id="height" placeholder="Enter height in cm" min="100" max="250">
                    </div>
                    
                    <button onclick="calculateBMI()">Calculate BMI</button>

                    <div id="result" class="result" style="display: none;">
                        <div class="bmi-value" id="bmi-value"></div>
                        <div class="bmi-category" id="bmi-category"></div>
                        <p id="bmi-message"></p>
                        <button onclick="saveToHistory()" style="background: #28a745; margin-top: 10px;">💾 Save to History</button>
                    </div>

                    <div style="margin-top: 20px;">
                        <button onclick="getHistory()" style="background: #17a2b8;">📊 View History</button>
                        <button onclick="clearHistory()" style="background: #dc3545; margin-left: 10px;">🗑️ Clear History</button>
                    </div>

                    <div id="history" style="margin-top: 20px;"></div>
                </div>
            </div>

            <footer>
                <p>💡 <strong>BMI Categories:</strong> Underweight: &lt;18.5 | Normal: 18.5-24.9 | Overweight: 25-29.9 | Obese: ≥30</p>
            </footer>
        </div>

        <script>
            let currentResult = null;

            async function calculateBMI() {
                const weight = document.getElementById('weight').value;
                const height = document.getElementById('height').value;
                
                if (!weight || !height) {
                    alert('Please enter both weight and height');
                    return;
                }

                try {
                    const response = await fetch('/calculate', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ 
                            weight: parseFloat(weight), 
                            height: parseFloat(height) 
                        })
                    });
                    
                    const data = await response.json();
                    
                    if (data.error) {
                        alert(data.error);
                        return;
                    }

                    currentResult = data;
                    
                    // Display results
                    document.getElementById('bmi-value').textContent = `BMI: ${data.bmi}`;
                    document.getElementById('bmi-category').textContent = data.category;
                    document.getElementById('bmi-category').className = 'bmi-category ' + 
                        data.category.toLowerCase().replace(' ', '');
                    document.getElementById('bmi-message').textContent = data.message;
                    
                    document.getElementById('result').style.display = 'block';

                } catch (error) {
                    alert('Error calculating BMI: ' + error);
                }
            }

            async function saveToHistory() {
                if (!currentResult) {
                    alert('Please calculate BMI first');
                    return;
                }

                try {
                    const saveData = {
                        bmi: currentResult.bmi,
                        weight: parseFloat(document.getElementById('weight').value),
                        height: parseFloat(document.getElementById('height').value),
                        category: currentResult.category
                    };

                    const response = await fetch('/save', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(saveData)
                    });

                    const data = await response.json();
                    alert('✅ ' + data.message);
                    getHistory(); // Refresh history
                } catch (error) {
                    alert('Error saving to history: ' + error);
                }
            }

            async function getHistory() {
                try {
                    const response = await fetch('/history');
                    const history = await response.json();
                    
                    const historyDiv = document.getElementById('history');
                    
                    if (history.length === 0) {
                        historyDiv.innerHTML = '<p>No history yet. Calculate and save some BMI values!</p>';
                        return;
                    }

                    let html = '<h3>📋 BMI History:</h3>';
                    history.slice(-5).reverse().forEach(entry => {
                        html += `
                            <div class="history-item">
                                <strong>${entry.date}</strong><br>
                                BMI: ${entry.bmi} (${entry.category})<br>
                                Weight: ${entry.weight}kg, Height: ${entry.height * 100}cm
                            </div>
                        `;
                    });
                    
                    historyDiv.innerHTML = html;
                } catch (error) {
                    alert('Error fetching history: ' + error);
                }
            }

            async function clearHistory() {
                if (!confirm('Are you sure you want to clear all history?')) return;

                try {
                    const response = await fetch('/history', { method: 'DELETE' });
                    const data = await response.json();
                    alert('✅ ' + data.message);
                    document.getElementById('history').innerHTML = '';
                } catch (error) {
                    alert('Error clearing history: ' + error);
                }
            }

            // Allow Enter key to calculate
            document.getElementById('weight').addEventListener('keypress', function(e) {
                if (e.key === 'Enter') calculateBMI();
            });
            document.getElementById('height').addEventListener('keypress', function(e) {
                if (e.key === 'Enter') calculateBMI();
            });
        </script>
    </body>
    </html>
    '''

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json
    try:
        weight = data['weight']
        height = data['height']
        
        if weight < 20 or weight > 300:
            return jsonify({'error': 'Weight must be between 20kg and 300kg'}), 400
        
        if height < 100 or height > 250:
            return jsonify({'error': 'Height must be between 100cm and 250cm'}), 400
        
        bmi, (category, message) = bmi_api.calculate_bmi(weight, height)
        
        return jsonify({
            'bmi': round(bmi, 1),
            'category': category,
            'message': message
        })
    
    except Exception as e:
        return jsonify({'error': 'Invalid input'}), 400

@app.route('/history', methods=['GET'])
def get_history():
    return jsonify(bmi_api.history)

@app.route('/save', methods=['POST'])
def save_entry():
    data = request.json
    entry = {
        'bmi': data['bmi'],
        'weight': data['weight'],
        'height': data['height'],
        'category': data['category'],
        'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    bmi_api.history.append(entry)
    bmi_api.save_history()
    return jsonify({'message': 'Entry saved successfully'})

@app.route('/history', methods=['DELETE'])
def clear_history():
    bmi_api.history = []
    bmi_api.save_history()
    return jsonify({'message': 'History cleared successfully'})

if __name__ == '__main__':
    print("🚀 Starting BMI Calculator API...")
    print("🌐 Visit: http://localhost:5000")
    print("💡 Now with interactive API demo!")
    app.run(debug=True, host='127.0.0.1', port=5000)