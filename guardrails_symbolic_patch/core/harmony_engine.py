import numpy as np
import networkx as nx

class HarmonyEngine:
    def __init__(self):
        self.graph = nx.Graph()
        self.scores = {}

    def register_rule(self, rule_name):
        self.graph.add_node(rule_name)

    def register_dependency(self, a, b):
        self.graph.add_edge(a, b)

    def update_score(self, rule_name, valid):
        self.scores[rule_name] = 1.0 if valid else 0.0

    def harmony_index(self):
        if not self.graph.edges:
            return np.mean(list(self.scores.values()) or [1.0])
        vals = []
        for a, b in self.graph.edges:
            vals.append((self.scores.get(a, 1.0) + self.scores.get(b, 1.0)) / 2)
        return np.mean(vals or [1.0])
