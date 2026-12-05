# Pilot Experiment – Conclusion

## 1. Experiment Overview

The pilot experiment evaluated four static analysis
tools:

- Semgrep
- Opengrep
- SonarQube Community Build
- Joern

The dataset consisted of 12 labelled test cases,
including 6 vulnerable and 6 safe implementations.

Three programming languages were evaluated:

- Python
- JavaScript
- Java

The experiment covered six database access frameworks:
Django, SQLAlchemy, Sequelize, Knex.js, Hibernate,
and Spring JDBC.

All test cases focused on CWE-89 (SQL Injection).

## 2. RQ1 – Detection Performance

Semgrep and Opengrep achieved a default precision
of 80%, recall of 66.67%, and F1-score of 72.73%.

Joern achieved a baseline recall of 100%, but its
precision was limited to 60% due to false positives.

SonarQube achieved a precision of 100%, but detected
only one of the six vulnerable test cases, resulting
in a recall of 16.67%.

After rule tuning, Semgrep, Opengrep, and Joern
correctly classified all 12 pilot test cases.

SonarQube showed no improvement in SQL injection
detection under the evaluated tuned configuration.

## 3. RQ2 – Tool Agreement and Combined Detection

Semgrep and Opengrep demonstrated identical
classification results in both configurations.

The baseline results showed differences between
the detection capabilities of the selected tools.

Combining tools using OR and AND strategies
demonstrated trade-offs between precision and recall.

In the tuned configuration, Semgrep, Opengrep,
and Joern produced identical classifications.

## 4. RQ3 – Error Pattern Analysis

The manual analysis identified several important
sources of classification errors:

- Parameterized queries incorrectly reported
  as vulnerable.
- Bound parameters incorrectly interpreted
  as unsafe data flows.
- Missed SQL string concatenation.
- Missed string and template interpolation.
- Limited detection of framework-specific
  database access methods.

The total number of false positives decreased
from 6 to 0 after tuning.

The total number of false negatives decreased
from 9 to 5.

Overall classification errors decreased by 66.67%.

## 5. Reproducibility

The experiment preserved:

- Tool versions and environment information.
- Default and tuned rule configurations.
- Labelled ground truth.
- Raw scan outputs.
- Automated evaluation scripts.
- Performance metrics.
- Tool agreement and combined detection results.
- Manual error analysis.
- Performance visualizations.

Joern's automated query results were also verified
against the interactive analysis results.

## 6. Limitations and Threats to Validity

The pilot dataset contains only 12 synthetic
test cases and cannot represent all real-world
SQL injection scenarios.

The tuned configurations were developed using
the pilot dataset. Therefore, perfect pilot
performance may reflect overfitting.

Joern's baseline uses researcher-defined queries
rather than a native default SQL injection ruleset.

Semgrep and Opengrep share technological origins,
which may influence their agreement.

SonarQube results are specific to the Community
Build version and the selected quality profiles.

The findings should not be generalized to all
versions, editions, or database frameworks.

## 7. Final Conclusion

The pilot experiment successfully established
a functional evaluation methodology for comparing
static analysis tools on SQL-related weaknesses.

The results suggest that framework-specific rule
tuning can improve SQL injection detection.

However, further evaluation on a larger independent
benchmark is required to determine whether these
improvements generalize beyond the pilot dataset.

The next phase will evaluate 180 labelled test cases
across three programming languages and six database
access frameworks using frozen tool configurations.
