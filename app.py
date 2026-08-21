import os
from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import numpy as np
import shap
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)

# --- DATABASE SETUP ---
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'agri_xai.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class MaintenanceLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    category = db.Column(db.String(50))
    status = db.Column(db.String(50))
    probability = db.Column(db.Float)
    details = db.Column(db.String(200))

with app.app_context():
    db.create_all()

# --- XAI MODEL ENGINE ---
def train_agri_model():
    # Features: [Moisture, Temp, Vibration, Flow]
    X = np.array([
        [50, 22, 1.0, 500], [45, 24, 1.1, 480], # Healthy
        [35, 26, 8.2, 400], [30, 30, 9.5, 350], # Mechanical Wear (High Vib)
        [10, 45, 1.5, 200], [5, 48, 2.0, 150]   # Env Stress (Hot/Dry)
    ])
    y = np.array([0, 0, 1, 1, 1, 1]) 
    return RandomForestClassifier(n_estimators=20, random_state=42).fit(X, y)

model = train_agri_model()
explainer = shap.TreeExplainer(model)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    inputs = np.array([[float(data['m']), float(data['t']), float(data['v']), float(data['f'])]])
    
    # Prediction logic
    prob = model.predict_proba(inputs)[0][1]
    
    # Determine Category for Logging
    if float(data['v']) > 6: cat = "Mechanical Wear"
    elif float(data['t']) > 38 or float(data['m']) < 15: cat = "Environmental Stress"
    else: cat = "Healthy"

    status = "Maintenance Required" if prob > 0.5 else "Optimal Health"

    # SHAP XAI
    shap_vals = explainer.shap_values(inputs)
    contribs = shap_vals[1][0] if isinstance(shap_vals, list) else shap_vals[0, :, 1]

    # Save to DB
    log = MaintenanceLog(category=cat, status=status, probability=prob*100)
    db.session.add(log)
    db.session.commit()

    return jsonify({
        'status': status,
        'prob': f"{prob*100:.1f}%",
        'category': cat,
        'explanation': {
            'Soil Moisture': float(contribs[0]),
            'Ambient Temp': float(contribs[1]),
            'Vibration': float(contribs[2]),
            'Flow Rate': float(contribs[3])
        }
    })

@app.route('/get_history')
def get_history():
    logs = MaintenanceLog.query.order_by(MaintenanceLog.timestamp.desc()).limit(5).all()
    return jsonify([{'time': l.timestamp.strftime("%H:%M"), 'cat': l.category, 'stat': l.status} for l in logs])

if __name__ == '__main__':
    app.run(debug=True)