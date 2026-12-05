
.DEFAULT_GOAL := help
.RECIPEPREFIX := >

PYTHON := .venv/bin/python

.PHONY: help validate evaluate analysis statistics figures reproduce

help:
> @echo "SAST ORM Benchmark - Replication Package"
> @echo "make validate    - Validate dataset and configurations"
> @echo "make evaluate    - Evaluate saved scanner results"
> @echo "make analysis    - Reproduce RQ1, RQ2 and RQ3"
> @echo "make statistics  - Reproduce statistical analysis"
> @echo "make figures     - Generate final figures"
> @echo "make reproduce   - Reproduce all saved-result analyses"

validate:
> sha256sum -c environment/frozen_dataset_sha256.txt
> sha256sum -c environment/frozen_configs_sha256.txt
> @echo "INTEGRITY VALIDATION: PASSED"

evaluate:
> $(PYTHON) scripts/evaluate_semgrep_full.py --mode default
> $(PYTHON) scripts/evaluate_semgrep_full.py --mode tuned
> $(PYTHON) scripts/evaluate_opengrep_full.py --mode default
> $(PYTHON) scripts/evaluate_opengrep_full.py --mode tuned
> $(PYTHON) scripts/evaluate_sonarqube_full.py --mode default
> $(PYTHON) scripts/evaluate_sonarqube_full.py --mode tuned
> $(PYTHON) scripts/evaluate_joern_full.py --mode baseline
> $(PYTHON) scripts/evaluate_joern_full.py --mode tuned
> @echo "TOOL EVALUATION: COMPLETED"

analysis:
> $(PYTHON) scripts/compare_tools_full.py
> $(PYTHON) scripts/analyze_performance_groups.py
> $(PYTHON) scripts/analyze_agreement_full.py
> $(PYTHON) scripts/analyze_combinations_full.py
> $(PYTHON) scripts/analyze_errors_full.py
> $(PYTHON) scripts/select_stratified_sample.py
> $(PYTHON) scripts/validate_manual_review.py
> @echo "RESEARCH QUESTION ANALYSIS: COMPLETED"

statistics:
> $(PYTHON) scripts/statistical_analysis.py
> $(PYTHON) scripts/confidence_intervals.py
> $(PYTHON) scripts/analyze_runtime.py
> $(PYTHON) scripts/analyze_repetitions.py
> @echo "STATISTICAL ANALYSIS: COMPLETED"

figures:
> $(PYTHON) scripts/generate_final_figures.py
> @echo "FIGURE GENERATION: COMPLETED"

reproduce:
> $(MAKE) validate
> $(MAKE) evaluate
> $(MAKE) analysis
> $(MAKE) statistics
> $(MAKE) figures
> @echo "======================================"
> @echo "REPLICATION FROM SAVED RESULTS: COMPLETED"
> @echo "======================================"
