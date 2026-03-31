
def detect_bruteforce(events):
    failed = [e for e in events if e.get("event") == "failed_login"]
    return len(failed) >= 5

def detect_privilege_escalation(events):
    return any(e.get("event") == "privilege_escalation" for e in events)
