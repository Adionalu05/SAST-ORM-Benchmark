# Pilot-Benchmark Overlap Review

## Objective

To assess potential overlap between the pilot dataset
and the full benchmark before the main SAST experiment.

## Exact Duplicate Detection

Pilot cases: 12
Benchmark cases: 180
Identical SHA-256 hashes: 0

No exact source-code duplicates were identified.

## Structural Similarity

Method: Normalized textual similarity using SequenceMatcher.
Threshold: 80%.
Total comparisons: 720.
Flagged pairs: 5.

## Manual Review

- B121: Hibernate string concatenation.
  Closely related to pilot case P009.

- B125: Hibernate String.format().
  Different SQL construction technique.

- B129: Hibernate LIKE concatenation.
  Different SQL predicate, but related concatenation mechanism.

- B123: Hibernate formatted() method.
  Different SQL construction technique.

- B151: Spring JDBC string concatenation.
  Closely related to pilot case P011.

## Decision

Retain all 180 benchmark cases.

Perform an additional sensitivity analysis excluding
B121 and B151 to assess the effect of pilot similarity.

## Limitations

Textual similarity does not establish semantic equivalence
or guarantee dataset independence.

The pilot and benchmark share common database APIs
and SQL injection mechanisms.

The tuned configurations must remain unchanged during
the main benchmark evaluation.
