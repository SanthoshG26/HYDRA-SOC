
from flask import Flask, render_template, jsonify
import json
from siem.correlation_engine import detect_bruteforce, detect_privilege_escalation
from ueba.anomaly_detector import compute_ueba_risk
from apt_engine.kill_chain_mapper import calculate_apt_risk
from risk_engine.fusion_calculator import calculate_final_risk
from soar.playbook_engine import execute_playbook

app = Flask(__name__)

with open("data/sample_logs.json") as f:
    logs = json.load(f)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/api/analyze")
def analyze():
    bruteforce = detect_bruteforce(logs)
    privilege = detect_privilege_escalation(logs)
    apt_risk = calculate_apt_risk(bruteforce, privilege)
    ueba_risk = compute_ueba_risk()
    alert_conf = 80 if bruteforce else 50
    final_score = calculate_final_risk(ueba_risk, apt_risk, alert_conf)
    playbook = execute_playbook(final_score)

    return jsonify({
        "UEBA Risk": ueba_risk,
        "APT Risk": apt_risk,
        "Alert Confidence": alert_conf,
        "Final Risk Score": final_score,
        "SOAR Action": playbook
    })

if __name__ == "__main__":
    app.run(debug=True)
