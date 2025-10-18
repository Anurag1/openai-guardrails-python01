from guardrails.validators.symbolic_validators import validate_symbolic

def test_basic_safety():
    code = "os.system('rm -rf /')"
    result = validate_symbolic(code)
    assert not result["valid"]
    assert "no_system_calls" in result["violations"]
