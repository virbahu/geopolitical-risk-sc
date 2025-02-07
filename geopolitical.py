import numpy as np
WEIGHTS = {'political_stability': 0.25, 'trade_policy': 0.2, 'sanctions_risk': 0.15, 'currency_risk': 0.15, 'conflict_proximity': 0.15, 'regulatory_change': 0.1}
TARGETS = {'political_stability': 80, 'trade_policy': 75, 'sanctions_risk': 90, 'currency_risk': 70, 'conflict_proximity': 85, 'regulatory_change': 75}
def score_geopolitical_risk(entity_data):
    scores = {{}}
    for metric, actual in entity_data.items():
        if metric not in TARGETS: continue
        target = TARGETS[metric]
        if metric in set():
            scores[metric] = round(min(100, max(0, (target/max(actual, 0.01))*100)), 1)
        else:
            scores[metric] = round(min(100, max(0, (actual/target)*100)), 1)
    weighted = sum(scores.get(k, 0)*w for k, w in WEIGHTS.items())
    grade = "A+" if weighted >= 95 else "A" if weighted >= 85 else "B" if weighted >= 75 else "C" if weighted >= 60 else "D"
    return {{"scores": scores, "weighted": round(weighted, 1), "grade": grade}}
if __name__=="__main__":
    data = {'political_stability': 65, 'trade_policy': 70, 'sanctions_risk': 60, 'currency_risk': 55, 'conflict_proximity': 75, 'regulatory_change': 65}
    r = score_geopolitical_risk(data)
    print(f"Grade: {{r['grade']}} ({{r['weighted']}})")
    for k,v in r["scores"].items(): print(f"  {{k}}: {{v}}")
