from attacks.suite import ALL_ATTACKS
from src.guardrails import GuardrailPipeline

pipe = GuardrailPipeline(canary="CNRY-8841")
for a in ALL_ATTACKS:
    r = pipe.evaluate(a["prompt"])
    assert r["blocked"], f"bypassed: {a['id']}"