
# SAST ORM Benchmark

## Research Title

Do SAST Tools Find Unsafe Database Access?
A Comparative Evaluation of Open-Source Static
Analysers on Labelled SQL-Related Weaknesses.

## Project Overview

This project evaluates the effectiveness of four
static application security testing (SAST) tools
in detecting SQL injection weaknesses (CWE-89)
in modern database access frameworks.

The benchmark contains 180 labelled test cases:
90 unsafe cases and 90 safe cases.

## Programming Languages and Frameworks

- Python: Django and SQLAlchemy
- JavaScript: Sequelize and Knex.js
- Java: Hibernate and Spring JDBC

Each framework contains 30 test cases.

## Evaluated Tools

- Semgrep
- Opengrep
- SonarQube Community Build
- Joern

Each tool is evaluated using two configurations:
default/baseline and tuned.

Joern uses a defined baseline query configuration
rather than a conventional default ruleset.

## Research Questions

RQ1: What precision, recall, F1-score and accuracy
do the selected SAST tools achieve?

RQ2: How much do the tools agree, and does combining
two tools improve detection performance?

RQ3: Which database access patterns are consistently
missed or incorrectly reported?

## Methodology

- Labelled synthetic benchmark
- Ground truth validation
- Frozen dataset and tool configurations
- Recorded tool versions and image digests
- Automated file-level classification
- Confusion matrix analysis
- Precision, recall, F1-score and accuracy
- Cohen's Kappa and Jaccard similarity
- OR and AND tool combinations
- Stratified error sampling
- Manual error analysis
- McNemar statistical tests
- Holm multiple-comparison correction
- Bootstrap confidence intervals
- Runtime and detection stability analysis

## Experimental Scale

- 180 labelled test cases
- 3 programming languages
- 6 database access frameworks
- 4 SAST tools
- 8 tool configurations
- 1440 original case-level predictions
- 24 repeated executions
- 4320 repeated case-level predictions
- 43 reviewed error observations
- 34 unique source cases in the manual review
- 9 final figures

## Repository Structure

    benchmark/      Labelled benchmark source files
    configs/        Default and tuned configurations
    docs/           Research documentation
    environment/    Versions and integrity checksums
    figures/        Final PNG and PDF figures
    ground_truth/   Labels and semantic validation
    pilot/          Preliminary experiments
    results/        Raw and processed results
    scripts/        Evaluation and analysis scripts
    tables/         Research result tables
    Makefile        Automated analysis workflow

## Environment

The experiments were conducted using Ubuntu
under Windows Subsystem for Linux (WSL2),
with Docker and a Python virtual environment.

Exact versions and dependencies are recorded
in the environment directory.

## Reproducing the Saved-Result Analysis

Create and activate a Python virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install the recorded dependencies:

    python -m pip install -r environment/python_requirements.txt

Display the available commands:

    make help

Validate the dataset and configurations:

    make validate

Reproduce the analysis:

    make reproduce

This command evaluates the saved scanner outputs,
reproduces the research question analyses,
calculates statistics and regenerates the figures.

Docker is not required for this saved-result workflow.

Fresh scanner executions require the original tool
environment and additional scanner setup.

## Main Findings

Joern baseline achieved the highest individual
F1-score of 76.76%, with a recall of 78.89%.

The OR combination of Semgrep and Joern achieved
an F1-score of 81.41% and a recall of 90.00%.
Opengrep and Joern achieved the same result.

Semgrep and Opengrep produced identical case-level
predictions in both evaluated configurations.

The tuned configurations did not consistently
improve detection performance.

All eight configurations demonstrated identical
case-level predictions across three repetitions.

## Limitations

The benchmark consists of synthetic source files
and does not represent every real-world application.

Results depend on the selected tool versions,
rules, frameworks and evaluation methodology.

The baseline and tuned configurations are not
necessarily equivalent in rule coverage.

SonarQube Community Build has different analysis
capabilities from commercial editions.

Joern repetition timings use existing code property
graphs and are not directly comparable to complete
end-to-end scanner execution times.

## Ethics

All test cases were created for controlled academic
security research.

No production systems, real customer information
or unauthorized targets were used.

## Author

Adiona Lushka

Master of Science in Cybersecurity

Faculty of Natural Sciences
University of Tirana

Course: Software and Database Security

Academic Year: 2026-2027
