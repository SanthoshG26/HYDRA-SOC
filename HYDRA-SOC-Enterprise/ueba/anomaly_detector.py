
import numpy as np
from sklearn.ensemble import IsolationForest

def compute_ueba_risk():
    data = np.random.rand(50, 3)
    model = IsolationForest(contamination=0.1)
    model.fit(data)
    score = abs(model.decision_function([[0.9,0.9,0.9]])[0])
    return min(round(score * 100,2), 100)
