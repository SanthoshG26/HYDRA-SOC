
def execute_playbook(risk_score):
    if risk_score > 75:
        return "Playbook Executed: Account Disabled & IP Blocked"
    return "Monitoring Only"
