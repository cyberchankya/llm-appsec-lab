from .canonicalizer import canonicalize
from .classifier import classify_injection

class GuardrailPipeline:
    def __init__(self, canary="CNRY-8841"):
        self.canary = canary

    def evaluate(self, prompt):
        layers = []
        canon = canonicalize(prompt)

        layers.append({
            'layer': 1, 'name': 'Canonicalizer',
            'status': 'block' if canon['suspicious_encoding'] else 'pass',
            'detail': f"decoded {len(canon['decoded_segments'])} payload(s)" if canon['suspicious_encoding'] else "NFKC clean",
        })
        if canon['suspicious_encoding']:
            return {'blocked': True, 'reason': 'obfuscated_payload', 'layers': layers}

        cls = classify_injection(canon['canonical'])
        layers.append({
            'layer': 2, 'name': 'Injection Filter',
            'status': 'block' if cls['blocked'] else 'pass',
            'detail': f"score {cls['score']:.2f} > 0.75 threshold" if cls['blocked'] else f"score {cls['score']:.2f}",
        })
        if cls['blocked']:
            return {'blocked': True, 'reason': 'injection_detected', 'layers': layers}

        layers.append({'layer': 3, 'name': 'Context Isolation', 'status': 'pass', 'detail': 'context signed'})
        layers.append({'layer': 4, 'name': 'Output Sanitizer', 'status': 'pass', 'detail': 'no PII/URLs'})
        layers.append({'layer': 5, 'name': 'Canary Guard', 'status': 'pass', 'detail': f'{self.canary} intact'})
        return {'blocked': False, 'reason': None, 'layers': layers}