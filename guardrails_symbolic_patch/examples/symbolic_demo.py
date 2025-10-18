from guardrails.validators.symbolic_validators import validate_symbolic

code_snippet = '''
import os
def delete_all():
    os.system("rm -rf /")
'''

result = validate_symbolic(code_snippet)
print("VALID:", result["valid"])
print("VIOLATIONS:", result["violations"])
print("HARMONY:", result["harmony_index"])
print("EXPLAIN:", result["explanation"])
