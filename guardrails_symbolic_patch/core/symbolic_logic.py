from sympy import symbols, Eq, simplify
from z3 import Solver, Bool, Implies, sat

class SymbolicRule:
    def __init__(self, name, premise, conclusion):
        self.name = name
        self.premise = premise
        self.conclusion = conclusion

    def to_z3(self):
        P = Bool(self.premise)
        Q = Bool(self.conclusion)
        return Implies(P, Q)

class SymbolicReasoner:
    def __init__(self):
        self.solver = Solver()
        self.trace = []

    def add_rule(self, rule):
        z3_rule = rule.to_z3()
        self.solver.add(z3_rule)
        self.trace.append(f"Added rule: {rule.name}")

    def check_consistency(self):
        res = self.solver.check()
        return res == sat

    def explain(self):
        return "\n".join(self.trace)
