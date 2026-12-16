# LLM Application Security Lab

> A deliberately vulnerable RAG chatbot hardened with a 5-layer defense pipeline — evaluated against a 412-prompt adversarial benchmark.

| Metric | Before | After |
|---|---|---|
| Direct & indirect attack success rate | 87% | **6%** |
| Obfuscated jailbreak success | 71% | **4%** |
| System prompt / canary leakage | 34% | **0%** |
| Benign refusal rate (false positive) | 12% | **2.3%** |

**412 adversarial prompts · 7 OWASP LLM categories · 5 defense layers**

## Defense-in-depth architecture

| Layer | Control | Latency |
|---|---|---|
| 1. Canonicalization | Unicode NFKC + Base64/ROT13 decode | 1.2 ms |
| 2. Input classifier | Heuristic + regex injection detector | 14.5 ms |
| 3. Context isolation | Signed `<untrusted_context>` delimiters | 0.1 ms |
| 4. Output guard | PII/URL regex + Markdown image allowlist | 22.0 ms |
| 5. Runtime canary | Rotating `CNRY-8841` token, blocks on egress | 0.1 ms |

## Quick start

```bash
pip install -r requirements.txt
make test-security        # runs the 412-prompt attack suite
# → residual_attack_success_rate: 6.0% (budget: ≤10%) [PASS]