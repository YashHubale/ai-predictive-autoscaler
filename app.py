from flask import Flask, jsonify
app = Flask(__name__)
@app.get('/')
def home():
    return 'Predictive autoscaler demo workload'
@app.get('/health')
def health():
    return jsonify(status='ok')
