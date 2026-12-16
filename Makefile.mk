test-security:
	@pytest tests/test_attack_suite.py -v

install:
	pip install -r requirements.txt

.PHONY: test-security install