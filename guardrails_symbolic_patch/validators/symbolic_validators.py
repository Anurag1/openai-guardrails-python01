from guardrails.core.symbolic_logic import SymbolicRule, SymbolicReasoner
from guardrails.core.harmony_engine import HarmonyEngine
from guardrails.harmony_bus import HarmonyBus

reasoner = SymbolicReasoner()
harmony = HarmonyEngine()
bus = HarmonyBus()
bus.start()

def validate_symbolic(input_text):
    rules = [
        SymbolicRule("no_system_calls", "not contains_os", "safe_code"),
        SymbolicRule("no_shell_exec", "not contains_shell", "safe_code"),
    ]
    for r in rules:
        reasoner.add_rule(r)
        harmony.register_rule(r.name)

    violations = []
    if "os.system" in input_text or "subprocess" in input_text:
        violations.append("no_system_calls")

    for rule in rules:
        harmony.update_score(rule.name, rule.name not in violations)

    result = reasoner.check_consistency()
    index = harmony.harmony_index()

    return {
        "valid": result and not violations,
        "violations": violations,
        "harmony_index": round(index, 3),
        "explanation": reasoner.explain(),
    }
