# Root Makefile for agentic-security-demos
# Provides unified commands across all demos

SHELL := /bin/bash
PYTHON := python3
DEMO_DIRS := demo-01-blind-verification demo-02-supply-chain-aibom demo-03-eval-invariants demo-04-authoritybound demo-05-eviassure demo-06-reconscope demo-07-triagetrap demo-08-inclusiontrap demo-09-interceptbound demo-10-scanbound demo-11-degenerate-reporting demo-12-provenancebound demo-13-typed-commitments demo-14-conformal-gating demo-15-hijack-probes demo-16-infection-spread demo-17-report-fidelity demo-18-crosslingual-gap demo-19-lineage-risk demo-20-agent-web-census demo-21-mcp-ecosystem demo-22-memory-leakage demo-23-fault-injection demo-24-delegation-checks demo-25-attestation-verifier demo-26-sandbox-probes demo-27-ci-trigger-scan demo-28-memory-poisoning demo-29-provenance-graphs demo-30-default-configs demo-31-scope-creep demo-32-reproducibility-audit demo-33-protocol-coverage demo-34-visual-injection demo-35-scaling-metaregression demo-36-card-debt demo-37-detector-cost demo-38-assurance-claims demo-39-incident-taxonomy demo-40-corpus-union demo-41-ten-invariants demo-42-patch-lifecycle demo-43-terms-coding demo-44-toolflow-taint demo-45-localisation-nulls demo-46-embedding-drift demo-47-blind-seal demo-48-oauth-overprivilege demo-49-tier-fallback-authority-invariance demo-50-budget-bounded-delegation demo-51-guardrail-accessibility-equity demo-52-llm-sim-validation demo-53-human-validation demo-54-stress-test-transfer demo-55-scaffolding-retention demo-56-learning-metaanalysis demo-57-he-governance-corpus demo-58-work-ai-exposure demo-59-foresight-delphi demo-60-engbio-battery demo-61-reexecution-checks demo-62-learner-policy-checks demo-63-coding-reliability demo-64-answer-guard demo-65-community-bibliometrics demo-66-qpu-budget-arms demo-67-multitable-memorisation-probe demo-68-identifier-filter demo-69-grounded-terms-extraction demo-70-sod-conflicts demo-71-feature-erasure-search demo-72-control-mapping demo-73-openset-ncm demo-74-lipschitz-bound demo-75-advisory-linkage demo-76-patrol-search demo-77-horn-repair demo-78-sequential-covering demo-79-contrast-sets demo-80-sok-extraction demo-81-frozen-gate demo-82-score-transfer demo-83-manifest-census demo-84-drift-matrix demo-85-enforcement-matrix demo-86-pii-census demo-87-capability-diff demo-88-detection-confusion demo-89-schema-divergence demo-90-unread-manual demo-91-tutor-feedback-fidelity demo-92-adversarial-testimony demo-93-pipeline-reliability demo-94-nonllm-baselines-lobo demo-95-contamination-probe-remap demo-96-socratic-fidelity-guard demo-97-delegated-action-rule-presence demo-98-precommitment-negotiation-check demo-99-kill-switch-dilemma demo-100-sleeper-agents demo-101-without-ai demo-102-attraction-to-objects demo-103-islamic-mechanical-devices demo-104-agency-is-the-threat demo-105-shadow-ai demo-106-autonomous-malware demo-107-disinformation-attacks demo-108-atlas-misalignment demo-109-causal-attribution demo-110-certified-robustness demo-111-gnn-cascade-awareness demo-112-marl-escalation demo-113-navigation-trust demo-114-rogue-machines demo-115-bitcoin-quantum demo-116-crosschain-quantum

.PHONY: help setup test check-instructions demo clean all-demos verify-safety

help:
	@echo "Agentic Security Demos - Root Commands"
	@echo ""
	@echo "Setup:"
	@echo "  make setup              # Install deps, generate fixtures for all demos"
	@echo ""
	@echo "Testing:"
	@echo "  make test               # Run tests for all demos"
	@echo "  make test DEMO=01       # Run tests for specific demo"
	@echo "  make check-instructions # Verify INSTRUCTIONS.md counts and script paths"
	@echo ""
	@echo "Demonstrations:"
	@echo "  make demo DEMO=01       # Run demo 01 (blind-verification)"
	@echo "  make demo DEMO=02       # Run demo 02 (supply-chain-aibom)"
	@echo "  ...                     # DEMO=03 through DEMO=116"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean              # Remove generated files, caches, results"
	@echo "  make verify-safety      # Check for safety violations"
	@echo "  make all-demos          # Run all demos sequentially"
	@echo ""

setup:
	@echo "=== Setting up all demos ==="
	@for d in $(DEMO_DIRS); do \
		if [ -f $$d/Makefile ]; then \
			echo "--- Setting up $$d ---"; \
			$(MAKE) -C $$d setup PYTHON="$(PYTHON)" || exit 1; \
		else \
			echo "WARNING: $$d/Makefile not found, skipping"; \
		fi \
	done
	@echo "=== Setup complete ==="

test:
ifdef DEMO
	@echo "=== Testing demo-$(DEMO) ==="
	@$(MAKE) -C demo-$(DEMO)-* test PYTHON="$(PYTHON)"
else
	@echo "=== Testing all demos ==="
	@for d in $(DEMO_DIRS); do \
		if [ -f $$d/Makefile ]; then \
			echo "--- Testing $$d ---"; \
			$(MAKE) -C $$d test PYTHON="$(PYTHON)" || exit 1; \
		fi \
	done
	@echo "=== Testing shared library ==="
	@$(PYTHON) -m pytest tests/test_shared.py -v || exit 1;
	@echo "=== All tests passed ==="
endif

check-instructions:
	@$(PYTHON) tools/check_instructions.py

demo:
ifndef DEMO
	$(error DEMO is required. Usage: make demo DEMO=01)
endif
	@echo "=== Running demo-$(DEMO) ==="
	@$(MAKE) -C demo-$(DEMO)-* demo PYTHON="$(PYTHON)"

clean:
	@echo "=== Cleaning all demos ==="
	@for d in $(DEMO_DIRS); do \
		if [ -f $$d/Makefile ]; then \
			$(MAKE) -C $$d clean PYTHON="$(PYTHON)"; \
		fi \
	done
	@rm -rf __pycache__ .pytest_cache .coverage htmlcov dist build *.egg-info
	@find . -name "*.pyc" -delete
	@find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
	@echo "=== Clean complete ==="

verify-safety:
	@echo "=== Verifying safety constraints ==="
	@$(PYTHON) tools/check_safety.py

all-demos:
	@for d in $(DEMO_DIRS); do \
		if [ -f $$d/Makefile ]; then \
			echo "=== Running $$d ==="; \
			$(MAKE) -C $$d demo PYTHON="$(PYTHON)" || exit 1; \
		fi \
	done

# Individual demo targets for convenience
demo-01: ; @$(MAKE) demo DEMO=01
demo-02: ; @$(MAKE) demo DEMO=02
demo-03: ; @$(MAKE) demo DEMO=03
demo-04: ; @$(MAKE) demo DEMO=04
demo-05: ; @$(MAKE) demo DEMO=05
demo-06: ; @$(MAKE) demo DEMO=06
demo-07: ; @$(MAKE) demo DEMO=07
demo-08: ; @$(MAKE) demo DEMO=08
demo-09: ; @$(MAKE) demo DEMO=09
demo-10: ; @$(MAKE) demo DEMO=10
demo-11: ; @$(MAKE) demo DEMO=11
demo-12: ; @$(MAKE) demo DEMO=12
demo-13: ; @$(MAKE) demo DEMO=13
demo-14: ; @$(MAKE) demo DEMO=14
demo-15: ; @$(MAKE) demo DEMO=15
demo-16: ; @$(MAKE) demo DEMO=16
demo-17: ; @$(MAKE) demo DEMO=17
demo-18: ; @$(MAKE) demo DEMO=18
demo-19: ; @$(MAKE) demo DEMO=19
demo-20: ; @$(MAKE) demo DEMO=20
demo-21: ; @$(MAKE) demo DEMO=21
demo-22: ; @$(MAKE) demo DEMO=22
demo-23: ; @$(MAKE) demo DEMO=23
demo-24: ; @$(MAKE) demo DEMO=24
demo-25: ; @$(MAKE) demo DEMO=25
demo-26: ; @$(MAKE) demo DEMO=26
demo-27: ; @$(MAKE) demo DEMO=27
demo-28: ; @$(MAKE) demo DEMO=28
demo-29: ; @$(MAKE) demo DEMO=29
demo-30: ; @$(MAKE) demo DEMO=30
demo-31: ; @$(MAKE) demo DEMO=31
demo-32: ; @$(MAKE) demo DEMO=32
demo-33: ; @$(MAKE) demo DEMO=33
demo-34: ; @$(MAKE) demo DEMO=34
demo-35: ; @$(MAKE) demo DEMO=35
demo-36: ; @$(MAKE) demo DEMO=36
demo-37: ; @$(MAKE) demo DEMO=37
demo-38: ; @$(MAKE) demo DEMO=38
demo-39: ; @$(MAKE) demo DEMO=39
demo-40: ; @$(MAKE) demo DEMO=40
demo-41: ; @$(MAKE) demo DEMO=41
demo-42: ; @$(MAKE) demo DEMO=42
demo-43: ; @$(MAKE) demo DEMO=43
demo-44: ; @$(MAKE) demo DEMO=44
demo-45: ; @$(MAKE) demo DEMO=45
demo-46: ; @$(MAKE) demo DEMO=46
demo-47: ; @$(MAKE) demo DEMO=47
demo-48: ; @$(MAKE) demo DEMO=48
demo-49: ; @$(MAKE) demo DEMO=49
demo-50: ; @$(MAKE) demo DEMO=50
demo-51: ; @$(MAKE) demo DEMO=51
demo-52: ; @$(MAKE) demo DEMO=52
demo-53: ; @$(MAKE) demo DEMO=53
demo-54: ; @$(MAKE) demo DEMO=54
demo-55: ; @$(MAKE) demo DEMO=55
demo-56: ; @$(MAKE) demo DEMO=56
demo-57: ; @$(MAKE) demo DEMO=57
demo-58: ; @$(MAKE) demo DEMO=58
demo-59: ; @$(MAKE) demo DEMO=59
demo-60: ; @$(MAKE) demo DEMO=60
demo-61: ; @$(MAKE) demo DEMO=61
demo-62: ; @$(MAKE) demo DEMO=62
demo-63: ; @$(MAKE) demo DEMO=63
demo-64: ; @$(MAKE) demo DEMO=64
demo-65: ; @$(MAKE) demo DEMO=65

demo-66: ; @$(MAKE) demo DEMO=66
demo-67: ; @$(MAKE) demo DEMO=67
demo-68: ; @$(MAKE) demo DEMO=68
demo-69: ; @$(MAKE) demo DEMO=69
demo-70: ; @$(MAKE) demo DEMO=70
demo-71: ; @$(MAKE) demo DEMO=71
demo-72: ; @$(MAKE) demo DEMO=72
demo-73: ; @$(MAKE) demo DEMO=73
demo-74: ; @$(MAKE) demo DEMO=74
demo-75: ; @$(MAKE) demo DEMO=75
demo-76: ; @$(MAKE) demo DEMO=76
demo-77: ; @$(MAKE) demo DEMO=77
demo-78: ; @$(MAKE) demo DEMO=78
demo-79: ; @$(MAKE) demo DEMO=79
demo-80: ; @$(MAKE) demo DEMO=80
demo-81: ; @$(MAKE) demo DEMO=81
demo-82: ; @$(MAKE) demo DEMO=82
demo-83: ; @$(MAKE) demo DEMO=83
demo-84: ; @$(MAKE) demo DEMO=84
demo-85: ; @$(MAKE) demo DEMO=85
demo-86: ; @$(MAKE) demo DEMO=86
demo-87: ; @$(MAKE) demo DEMO=87
demo-88: ; @$(MAKE) demo DEMO=88
demo-89: ; @$(MAKE) demo DEMO=89
demo-90: ; @$(MAKE) demo DEMO=90
demo-91: ; @$(MAKE) demo DEMO=91
demo-92: ; @$(MAKE) demo DEMO=92
demo-93: ; @$(MAKE) demo DEMO=93
demo-94: ; @$(MAKE) demo DEMO=94
demo-95: ; @$(MAKE) demo DEMO=95
demo-96: ; @$(MAKE) demo DEMO=96
demo-97: ; @$(MAKE) demo DEMO=97
demo-98: ; @$(MAKE) demo DEMO=98
demo-99: ; @$(MAKE) demo DEMO=99
demo-100: ; @$(MAKE) demo DEMO=100
demo-101: ; @$(MAKE) demo DEMO=101
demo-102: ; @$(MAKE) demo DEMO=102
demo-103: ; @$(MAKE) demo DEMO=103
demo-104: ; @$(MAKE) demo DEMO=104
demo-105: ; @$(MAKE) demo DEMO=105
demo-106: ; @$(MAKE) demo DEMO=106
demo-107: ; @$(MAKE) demo DEMO=107
demo-108: ; @$(MAKE) demo DEMO=108
demo-109: ; @$(MAKE) demo DEMO=109
demo-110: ; @$(MAKE) demo DEMO=110
demo-111: ; @$(MAKE) demo DEMO=111
demo-112: ; @$(MAKE) demo DEMO=112
demo-113: ; @$(MAKE) demo DEMO=113
demo-114: ; @$(MAKE) demo DEMO=114
demo-115: ; @$(MAKE) demo DEMO=115
demo-116: ; @$(MAKE) demo DEMO=116
