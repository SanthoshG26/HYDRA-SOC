
def calculate_final_risk(ueba_risk, apt_risk, alert_conf):
    final_score = (0.4 * ueba_risk) + (0.4 * apt_risk) + (0.2 * alert_conf)
    return round(final_score, 2)
