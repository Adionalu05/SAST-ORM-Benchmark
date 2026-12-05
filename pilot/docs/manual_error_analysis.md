# RQ3 – Manual Error Pattern Analysis

## 1. Objective

The objective of this analysis is to identify SQL-related programming patterns that are consistently missed or incorrectly reported by the selected static analysis tools.

The pilot dataset consists of 12 labelled test cases covering three programming languages and six database access frameworks. All cases focus on CWE-89 (SQL Injection).

## 2. False Positive Analysis

### 2.1 Django – Parameterized Query (P002)

The safe Django implementation separates the SQL statement from user-controlled input through parameter binding.

Semgrep, Opengrep and Joern incorrectly classified this implementation as vulnerable in their default or baseline configurations.

These findings illustrate the importance of distinguishing between user-controlled data incorporated into SQL syntax and data passed through legitimate parameter-binding mechanisms.

### 2.2 Sequelize – Bound Parameters (P006)

The implementation uses bound parameters to separate user input from the SQL statement.

Joern Baseline incorrectly reported this case as vulnerable. The tuned configuration eliminated this false positive.

### 2.3 Knex.js – Parameterized Query (P008)

The implementation uses SQL placeholders and passes user-controlled input through a separate parameter array.

Joern Baseline incorrectly classified the implementation as vulnerable. The tuned configuration correctly classified the case.

### 2.4 Spring JDBC – Parameterized Query (P012)

The implementation passes user-controlled input as a separate argument to the database access method.

Joern Baseline reported a false positive, whereas the tuned configuration correctly classified the implementation.

## 3. False Negative Analysis

### 3.1 Django and SQLAlchemy – String Interpolation (P001 and P003)

Both implementations incorporate user-controlled input directly into dynamically constructed SQL statements.

SonarQube failed to identify both vulnerable implementations under the default and expanded quality profiles.

### 3.2 Sequelize – Template Interpolation (P005)

The vulnerable implementation constructs an SQL statement using JavaScript template interpolation.

SonarQube failed to detect this vulnerability in both configurations.

### 3.3 Knex.js – Template Interpolation (P007)

User-controlled input is directly incorporated into a dynamically constructed SQL query passed to the raw database access method.

Semgrep, Opengrep and SonarQube failed to identify this vulnerability in their default configurations.

The tuned Semgrep and Opengrep configurations successfully detected the vulnerable implementation.

### 3.4 Hibernate – String Concatenation (P009)

The vulnerable implementation retrieves user-controlled input through getParameter(), concatenates it into an SQL statement and passes the resulting query to createNativeQuery().

Semgrep, Opengrep and SonarQube failed to detect this vulnerability in their default configurations.

The tuned Semgrep and Opengrep configurations successfully identified the vulnerable implementation.

## 4. Impact of Rule Tuning

The default and baseline configurations produced 15 classification errors, consisting of six false positives and nine false negatives.

After tuning, the total number of errors decreased to five, representing a reduction of 66.67%.

Semgrep, Opengrep and Joern achieved perfect classification on the pilot dataset. SonarQube continued to produce five false negatives.

The tuned Joern implementation introduced additional checks for dynamically constructed SQL influenced by user-controlled input, reducing false positives associated with parameterized queries.

## 5. Limitations and Threats to Validity

The pilot dataset contains only 12 synthetic test cases. Therefore, the observed results cannot be generalized to production applications.

The tuned configurations were developed using the pilot cases, introducing a potential risk of overfitting.

Joern uses a researcher-defined baseline rather than a native default SQL injection scanner. Its current tuned queries also focus on dynamically constructed SELECT statements.

The observed classification errors do not independently establish the internal technical causes of every missed or incorrectly reported vulnerability.

The tuned configurations must be evaluated on a separate, larger benchmark without further adjustment based on its evaluation results.

## 6. Conclusion

The pilot experiment demonstrates that framework-specific SQL construction patterns and parameter-binding mechanisms influence static analysis performance.

Rule tuning substantially improved detection performance within the pilot dataset. However, independent evaluation on the main benchmark is necessary to determine whether these improvements generalize across more diverse database access patterns.
