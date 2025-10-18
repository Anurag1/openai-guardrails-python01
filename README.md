# 🧠 Guardrails++ — Symbolic Reasoning Edition

> A fully deterministic, self-reasoning extension of OpenAI Guardrails.
> Moves validation from static string checks to **symbolic logic**, **semantic harmony**, and **self-learning rules**.

---

## 🚀 Features

| Capability | Description |
|-------------|--------------|
| 🧮 **Symbolic Validation** | Translates text rules into logical constraints (Z3 + SymPy) |
| ⚖️ **Harmony Engine** | Quantifies coherence between all rules (Harmony Index) |
| 🔁 **Meta-Reflection** | Learns new rules automatically from recurring validation failures |
| 🔗 **Harmony Bus** | Lightweight message system connecting all reasoning modules |
| 🧩 **Extensible** | Works as a plug-in validator inside existing Guardrails pipelines |
| 🧠 **Explainable** | Every validation step outputs a proof trace |

---

## 📦 Installation

```bash
git clone https://github.com/<your_username>/guardrails-symbolic.git
cd guardrails-symbolic
pip install -r requirements.txt
```

---

## 🧩 Example Usage

```python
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
```

---

## ⚙️ Run Tests

```bash
pytest -v tests/
```

---

## 🧠 Continuous Integration (CI)

This repo includes a GitHub Actions workflow that:
- Installs dependencies
- Runs the demo
- Executes unit tests
