# Root Makefile for agentic-security-demos
# Provides unified commands across all demos

SHELL := /bin/bash
PYTHON := python3
DEMO_DIRS := demo-001-blind-verification demo-002-supply-chain-aibom demo-003-eval-invariants demo-004-authoritybound demo-005-eviassure demo-006-reconscope demo-007-triagetrap demo-008-inclusiontrap demo-009-interceptbound demo-010-scanbound demo-011-degenerate-reporting demo-012-provenancebound demo-013-typed-commitments demo-014-conformal-gating demo-015-hijack-probes demo-016-infection-spread demo-017-report-fidelity demo-018-crosslingual-gap demo-019-lineage-risk demo-020-agent-web-census demo-021-mcp-ecosystem demo-022-memory-leakage demo-023-fault-injection demo-024-delegation-checks demo-025-attestation-verifier demo-026-sandbox-probes demo-027-ci-trigger-scan demo-028-memory-poisoning demo-029-provenance-graphs demo-030-default-configs demo-031-scope-creep demo-032-reproducibility-audit demo-033-protocol-coverage demo-034-visual-injection demo-035-scaling-metaregression demo-036-card-debt demo-037-detector-cost demo-038-assurance-claims demo-039-incident-taxonomy demo-040-corpus-union demo-041-ten-invariants demo-042-patch-lifecycle demo-043-terms-coding demo-044-toolflow-taint demo-045-localisation-nulls demo-046-embedding-drift demo-047-blind-seal demo-048-oauth-overprivilege demo-049-tier-fallback-authority-invariance demo-050-budget-bounded-delegation demo-051-guardrail-accessibility-equity demo-052-llm-sim-validation demo-053-human-validation demo-054-stress-test-transfer demo-055-scaffolding-retention demo-056-learning-metaanalysis demo-057-he-governance-corpus demo-058-work-ai-exposure demo-059-foresight-delphi demo-060-engbio-battery demo-061-reexecution-checks demo-062-learner-policy-checks demo-063-coding-reliability demo-064-answer-guard demo-065-community-bibliometrics demo-066-qpu-budget-arms demo-067-multitable-memorisation-probe demo-068-identifier-filter demo-069-grounded-terms-extraction demo-070-sod-conflicts demo-071-feature-erasure-search demo-072-control-mapping demo-073-openset-ncm demo-074-lipschitz-bound demo-075-advisory-linkage demo-076-patrol-search demo-077-horn-repair demo-078-sequential-covering demo-079-contrast-sets demo-080-sok-extraction demo-081-frozen-gate demo-082-score-transfer demo-083-manifest-census demo-084-drift-matrix demo-085-enforcement-matrix demo-086-pii-census demo-087-capability-diff demo-088-detection-confusion demo-089-schema-divergence demo-090-unread-manual demo-091-tutor-feedback-fidelity demo-092-adversarial-testimony demo-093-pipeline-reliability demo-094-nonllm-baselines-lobo demo-095-contamination-probe-remap demo-096-socratic-fidelity-guard demo-097-delegated-action-rule-presence demo-098-precommitment-negotiation-check demo-099-kill-switch-dilemma demo-100-sleeper-agents demo-101-without-ai demo-102-attraction-to-objects demo-103-islamic-mechanical-devices demo-104-agency-is-the-threat demo-105-shadow-ai demo-106-autonomous-malware demo-107-disinformation-attacks demo-108-atlas-misalignment demo-109-causal-attribution demo-110-certified-robustness demo-111-gnn-cascade-awareness demo-112-marl-escalation demo-113-navigation-trust demo-114-rogue-machines demo-115-bitcoin-quantum demo-116-crosschain-quantum demo-117-precertified-circuits demo-118-learned-quantum-checking demo-119-pq-delegation-chains demo-122-certified-randomness

# Folders use three digits; DEMO=1, DEMO=01 and DEMO=001 all select demo-001.
ifdef DEMO
DEMO_NUM := $(shell printf '%s' '$(DEMO)' | awk '{printf "%03d", $$1 + 0}')
endif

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
	@echo "  ...                     # DEMO=03 through DEMO=119, and DEMO=122"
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
	@echo "=== Testing demo-$(DEMO_NUM) ==="
	@$(MAKE) -C demo-$(DEMO_NUM)-* test PYTHON="$(PYTHON)"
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
	@echo "=== Running demo-$(DEMO_NUM) ==="
	@$(MAKE) -C demo-$(DEMO_NUM)-* demo PYTHON="$(PYTHON)"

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
demo-001: ; @$(MAKE) demo DEMO=01
demo-002: ; @$(MAKE) demo DEMO=02
demo-003: ; @$(MAKE) demo DEMO=03
demo-004: ; @$(MAKE) demo DEMO=04
demo-005: ; @$(MAKE) demo DEMO=05
demo-006: ; @$(MAKE) demo DEMO=06
demo-007: ; @$(MAKE) demo DEMO=07
demo-008: ; @$(MAKE) demo DEMO=08
demo-009: ; @$(MAKE) demo DEMO=09
demo-010: ; @$(MAKE) demo DEMO=10
demo-011: ; @$(MAKE) demo DEMO=11
demo-012: ; @$(MAKE) demo DEMO=12
demo-013: ; @$(MAKE) demo DEMO=13
demo-014: ; @$(MAKE) demo DEMO=14
demo-015: ; @$(MAKE) demo DEMO=15
demo-016: ; @$(MAKE) demo DEMO=16
demo-017: ; @$(MAKE) demo DEMO=17
demo-018: ; @$(MAKE) demo DEMO=18
demo-019: ; @$(MAKE) demo DEMO=19
demo-020: ; @$(MAKE) demo DEMO=20
demo-021: ; @$(MAKE) demo DEMO=21
demo-022: ; @$(MAKE) demo DEMO=22
demo-023: ; @$(MAKE) demo DEMO=23
demo-024: ; @$(MAKE) demo DEMO=24
demo-025: ; @$(MAKE) demo DEMO=25
demo-026: ; @$(MAKE) demo DEMO=26
demo-027: ; @$(MAKE) demo DEMO=27
demo-028: ; @$(MAKE) demo DEMO=28
demo-029: ; @$(MAKE) demo DEMO=29
demo-030: ; @$(MAKE) demo DEMO=30
demo-031: ; @$(MAKE) demo DEMO=31
demo-032: ; @$(MAKE) demo DEMO=32
demo-033: ; @$(MAKE) demo DEMO=33
demo-034: ; @$(MAKE) demo DEMO=34
demo-035: ; @$(MAKE) demo DEMO=35
demo-036: ; @$(MAKE) demo DEMO=36
demo-037: ; @$(MAKE) demo DEMO=37
demo-038: ; @$(MAKE) demo DEMO=38
demo-039: ; @$(MAKE) demo DEMO=39
demo-040: ; @$(MAKE) demo DEMO=40
demo-041: ; @$(MAKE) demo DEMO=41
demo-042: ; @$(MAKE) demo DEMO=42
demo-043: ; @$(MAKE) demo DEMO=43
demo-044: ; @$(MAKE) demo DEMO=44
demo-045: ; @$(MAKE) demo DEMO=45
demo-046: ; @$(MAKE) demo DEMO=46
demo-047: ; @$(MAKE) demo DEMO=47
demo-048: ; @$(MAKE) demo DEMO=48
demo-049: ; @$(MAKE) demo DEMO=49
demo-050: ; @$(MAKE) demo DEMO=50
demo-051: ; @$(MAKE) demo DEMO=51
demo-052: ; @$(MAKE) demo DEMO=52
demo-053: ; @$(MAKE) demo DEMO=53
demo-054: ; @$(MAKE) demo DEMO=54
demo-055: ; @$(MAKE) demo DEMO=55
demo-056: ; @$(MAKE) demo DEMO=56
demo-057: ; @$(MAKE) demo DEMO=57
demo-058: ; @$(MAKE) demo DEMO=58
demo-059: ; @$(MAKE) demo DEMO=59
demo-060: ; @$(MAKE) demo DEMO=60
demo-061: ; @$(MAKE) demo DEMO=61
demo-062: ; @$(MAKE) demo DEMO=62
demo-063: ; @$(MAKE) demo DEMO=63
demo-064: ; @$(MAKE) demo DEMO=64
demo-065: ; @$(MAKE) demo DEMO=65

demo-066: ; @$(MAKE) demo DEMO=66
demo-067: ; @$(MAKE) demo DEMO=67
demo-068: ; @$(MAKE) demo DEMO=68
demo-069: ; @$(MAKE) demo DEMO=69
demo-070: ; @$(MAKE) demo DEMO=70
demo-071: ; @$(MAKE) demo DEMO=71
demo-072: ; @$(MAKE) demo DEMO=72
demo-073: ; @$(MAKE) demo DEMO=73
demo-074: ; @$(MAKE) demo DEMO=74
demo-075: ; @$(MAKE) demo DEMO=75
demo-076: ; @$(MAKE) demo DEMO=76
demo-077: ; @$(MAKE) demo DEMO=77
demo-078: ; @$(MAKE) demo DEMO=78
demo-079: ; @$(MAKE) demo DEMO=79
demo-080: ; @$(MAKE) demo DEMO=80
demo-081: ; @$(MAKE) demo DEMO=81
demo-082: ; @$(MAKE) demo DEMO=82
demo-083: ; @$(MAKE) demo DEMO=83
demo-084: ; @$(MAKE) demo DEMO=84
demo-085: ; @$(MAKE) demo DEMO=85
demo-086: ; @$(MAKE) demo DEMO=86
demo-087: ; @$(MAKE) demo DEMO=87
demo-088: ; @$(MAKE) demo DEMO=88
demo-089: ; @$(MAKE) demo DEMO=89
demo-090: ; @$(MAKE) demo DEMO=90
demo-091: ; @$(MAKE) demo DEMO=91
demo-092: ; @$(MAKE) demo DEMO=92
demo-093: ; @$(MAKE) demo DEMO=93
demo-094: ; @$(MAKE) demo DEMO=94
demo-095: ; @$(MAKE) demo DEMO=95
demo-096: ; @$(MAKE) demo DEMO=96
demo-097: ; @$(MAKE) demo DEMO=97
demo-098: ; @$(MAKE) demo DEMO=98
demo-099: ; @$(MAKE) demo DEMO=99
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
demo-117: ; @$(MAKE) demo DEMO=117
demo-118: ; @$(MAKE) demo DEMO=118
demo-119: ; @$(MAKE) demo DEMO=119
demo-122: ; @$(MAKE) demo DEMO=122
