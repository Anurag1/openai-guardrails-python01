import json
from collections import Counter

class MetaReflector:
    def __init__(self, log_path="validation_log.json"):
        self.log_path = log_path

    def analyze(self):
        try:
            with open(self.log_path) as f:
                logs = json.load(f)
        except FileNotFoundError:
            return []
        fails = [l["rule"] for l in logs if not l["passed"]]
        counter = Counter(fails)
        return [(r, c) for r, c in counter.items() if c > 3]

    def induce_rules(self, failures):
        new_rules = []
        for rule_name, freq in failures:
            new_rule = f"auto_induced_{rule_name}_fix"
            new_rules.append(new_rule)
        return new_rules
