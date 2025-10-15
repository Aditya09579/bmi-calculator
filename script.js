class BMICalculator {
    constructor() {
        this.history = JSON.parse(localStorage.getItem('bmiHistory')) || [];
        this.initializeElements();
        this.setupEventListeners();
        this.initializeChart();
        this.loadHistory();
    }

    initializeElements() {
        this.weightInput = document.getElementById('weight');
        this.heightInput = document.getElementById('height');
        this.calculateBtn = document.getElementById('calculate-btn');
        this.saveBtn = document.getElementById('save-btn');
        this.clearBtn = document.getElementById('clear-btn');
        this.bmiValue = document.getElementById('bmi-value');
        this.bmiCategory = document.getElementById('bmi-category');
        this.bmiMessage = document.getElementById('bmi-message');
        this.chart = null;
    }

    setupEventListeners() {
        this.calculateBtn.addEventListener('click', () => this.calculateBMI());
        this.saveBtn.addEventListener('click', () => this.saveToHistory());
        this.clearBtn.addEventListener('click', () => this.clearHistory());
        
        // Calculate on Enter key
        [this.weightInput, this.heightInput].forEach(input => {
            input.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') this.calculateBMI();
            });
        });
    }

    initializeChart() {
        const ctx = document.getElementById('bmiChart').getContext('2d');
        this.chart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: [],
                datasets: [{
                    label: 'BMI Trend',
                    data: [],
                    borderColor: '#3498db',
                    backgroundColor: 'rgba(52, 152, 219, 0.1)',
                    borderWidth: 3,
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    title: {
                        display: true,
                        text: 'Your BMI Progress Over Time'
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                return `BMI: ${context.parsed.y.toFixed(1)}`;
                            }
                        }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: false,
                        title: {
                            display: true,
                            text: 'BMI Value'
                        },
                        min: 15,
                        max: 35
                    }
                }
            }
        });
    }

    calculateBMI() {
        const weight = parseFloat(this.weightInput.value);
        const height = parseFloat(this.heightInput.value) / 100; // Convert cm to meters

        // Input validation
        if (!this.validateInputs(weight, height)) {
            return;
        }

        const bmi = weight / (height * height);
        this.displayResult(bmi);
    }

    validateInputs(weight, height) {
        if (!weight || !height) {
            this.showError('Please enter both weight and height');
            return false;
        }

        if (weight < 20 || weight > 300) {
            this.showError('Please enter a valid weight between 20kg and 300kg');
            return false;
        }

        if (height * 100 < 100 || height * 100 > 250) {
            this.showError('Please enter a valid height between 100cm and 250cm');
            return false;
        }

        return true;
    }

    showError(message) {
        this.bmiValue.textContent = '--';
        this.bmiCategory.textContent = 'Error';
        this.bmiCategory.className = 'bmi-category category-obese';
        this.bmiMessage.textContent = message;
    }

    displayResult(bmi) {
        const roundedBMI = bmi.toFixed(1);
        const category = this.getBMICategory(bmi);
        const message = this.getHealthMessage(bmi);

        this.bmiValue.textContent = roundedBMI;
        this.bmiCategory.textContent = category.name;
        this.bmiCategory.className = `bmi-category category-${category.class}`;
        this.bmiMessage.innerHTML = message;

        // Add visual feedback
        this.bmiValue.style.transform = 'scale(1.1)';
        setTimeout(() => {
            this.bmiValue.style.transform = 'scale(1)';
        }, 300);
    }

    getBMICategory(bmi) {
        if (bmi < 18.5) {
            return { name: 'Underweight', class: 'underweight' };
        } else if (bmi < 25) {
            return { name: 'Normal Weight', class: 'normal' };
        } else if (bmi < 30) {
            return { name: 'Overweight', class: 'overweight' };
        } else {
            return { name: 'Obese', class: 'obese' };
        }
    }

    getHealthMessage(bmi) {
        if (bmi < 18.5) {
            return '💡 <strong>Recommendation:</strong> Consider consulting a nutritionist for healthy weight gain strategies.';
        } else if (bmi < 25) {
            return '🎉 <strong>Excellent!</strong> Maintain your current lifestyle with balanced diet and regular exercise.';
        } else if (bmi < 30) {
            return '⚠️ <strong>Recommendation:</strong> Regular exercise and dietary adjustments can help reach a healthier weight.';
        } else {
            return '🚨 <strong>Important:</strong> Consider consulting a healthcare provider for personalized weight management advice.';
        }
    }

    saveToHistory() {
        const currentBMI = this.bmiValue.textContent;
        if (currentBMI === '--') {
            alert('Please calculate your BMI first!');
            return;
        }

        const entry = {
            bmi: parseFloat(currentBMI),
            weight: parseFloat(this.weightInput.value),
            height: parseFloat(this.heightInput.value),
            date: new Date().toLocaleDateString('en-US', {
                year: 'numeric',
                month: 'short',
                day: 'numeric',
                hour: '2-digit',
                minute: '2-digit'
            }),
            timestamp: Date.now()
        };

        this.history.push(entry);
        this.saveHistory();
        this.loadHistory();
        
        // Visual feedback
        this.saveBtn.textContent = '✓ Saved!';
        setTimeout(() => {
            this.saveBtn.textContent = 'Save Current BMI';
        }, 2000);
    }

    saveHistory() {
        localStorage.setItem('bmiHistory', JSON.stringify(this.history));
    }

    loadHistory() {
        // Sort by timestamp (newest first)
        this.history.sort((a, b) => b.timestamp - a.timestamp);
        
        // Update chart
        this.updateChart();
    }

    updateChart() {
        const recentHistory = this.history.slice(-10).reverse(); // Last 10 entries
        
        this.chart.data.labels = recentHistory.map(entry => 
            new Date(entry.timestamp).toLocaleDateString()
        );
        this.chart.data.datasets[0].data = recentHistory.map(entry => entry.bmi);
        this.chart.update();
    }

    clearHistory() {
        if (confirm('Are you sure you want to clear all your BMI history? This cannot be undone.')) {
            this.history = [];
            localStorage.removeItem('bmiHistory');
            this.loadHistory();
            
            // Visual feedback
            this.clearBtn.textContent = '✓ Cleared!';
            setTimeout(() => {
                this.clearBtn.textContent = 'Clear History';
            }, 2000);
        }
    }
}

// Initialize the BMI Calculator when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new BMICalculator();
});