
def calculate_apt_risk(bruteforce, privilege_escalation):
    score = 0
    if bruteforce:
        score += 40
    if privilege_escalation:
        score += 40
    return score
