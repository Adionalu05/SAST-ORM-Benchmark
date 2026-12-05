# SAST ORM Benchmark - Dataset Design

## 1. Objective

The objective is to evaluate the ability of open-source
static analysis tools to detect SQL injection (CWE-89)
in modern ORM and query-builder implementations.

## 2. Dataset Composition

Total test cases: 180
Safe cases: 90
Unsafe cases: 90
Programming languages: 3
Database access frameworks: 6

Python:
- Django: 30 cases
- SQLAlchemy: 30 cases

JavaScript:
- Sequelize: 30 cases
- Knex.js: 30 cases

Java:
- Hibernate: 30 cases
- Spring JDBC: 30 cases

Each framework contains 15 safe and 15 unsafe cases.

## 3. Code Patterns

1. String concatenation
2. String interpolation
3. String formatting
4. Positional parameters
5. Named parameters
6. Dynamic WHERE clauses
7. Dynamic ORDER BY
8. Dynamic table names
9. Dynamic column names
10. LIKE queries
11. IN clauses
12. Query builder expressions
13. Conditional query construction
14. Indirect data flow and helper functions
15. Input validation and allowlisting

Patterns are adapted to the APIs and capabilities
of each framework.

## 4. Ground Truth

Each test case contains the following metadata:

- case_id
- language
- framework
- file_path
- cwe
- expected_label
- pattern

Unsafe cases contain user-controlled input that can
alter SQL query structure.

Safe cases use appropriate parameter binding,
safe query-builder APIs or strict allowlisting.

The safe label refers specifically to SQL injection.

## 5. Evaluation Tools

- Semgrep
- Opengrep
- SonarQube Community Build
- Joern

Each tool is evaluated using default or baseline
and tuned configurations.

## 6. Experimental Independence

The 12 pilot cases are excluded from the main dataset.
The configurations are frozen before final evaluation.

Main benchmark cases must not be used to tune rules.

## 7. Dataset Validation

- Unique case identifiers
- Valid file paths
- Balanced safe and unsafe cases
- Syntax and compilation checks where applicable
- Manual ground truth review
- Duplicate and near-duplicate inspection

## 8. Ethical Considerations

All test cases are synthetic and intended for
controlled academic security research.

No real credentials, personal data or production
databases are used.
