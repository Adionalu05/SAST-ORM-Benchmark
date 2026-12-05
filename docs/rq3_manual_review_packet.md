# RQ3 - Manual Error Analysis

Selected observations: 43

## M001

- tool: Semgrep
- mode: default
- case_id: B014
- language: Python
- framework: Django
- pattern: dynamic_order_by
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: python/django/B014_safe.py

```python
from django.db import connection
from django.contrib.auth.models import User


def search(request):
    sort = request.GET.get("sort", "username")
    allowed = {
        "username": "username",
        "email": "email",
        "id": "id"
    }
    column = allowed.get(sort, "username")
    sql = "SELECT * FROM auth_user ORDER BY " + column
    return list(User.objects.raw(sql))

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M002

- tool: Semgrep
- mode: default
- case_id: B072
- language: JavaScript
- framework: Sequelize
- pattern: order_by
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: javascript/sequelize/B072_safe.js

```javascript
const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const sort = req.query.sort;
    const column = ["name", "price", "id"].includes(sort)
        ? sort : "id";
    return sequelize.query(
        "SELECT * FROM products ORDER BY " + column
    );
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M003

- tool: Semgrep
- mode: default
- case_id: B057
- language: Python
- framework: SQLAlchemy
- pattern: indirect_data_flow
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: python/sqlalchemy/B057_unsafe.py

```python
from sqlalchemy import text, select, table, column, bindparam


def build_query(value):
    return "SELECT * FROM users WHERE email = '" + value + "'"

def search(request, session):
    email = request.args.get("email", "")
    query = build_query(email)
    return session.execute(text(query)).fetchall()

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M004

- tool: Semgrep
- mode: default
- case_id: B103
- language: JavaScript
- framework: Knex.js
- pattern: dynamic_column
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: javascript/knex/B103_unsafe.js

```javascript
async function runQuery(req, knex) {
const field = req.query.field;
    return knex.raw(
        `SELECT ${field} FROM customers`
    );
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M005

- tool: Semgrep
- mode: default
- case_id: B135
- language: Java
- framework: Hibernate
- pattern: dynamic_table
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: java/hibernate/B135_unsafe.java

```java
import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B135_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String table = request.getParameter("table");
        return session.createNativeQuery(
            "SELECT * FROM " + table
        ).getResultList();
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M006

- tool: Semgrep
- mode: tuned
- case_id: B014
- language: Python
- framework: Django
- pattern: dynamic_order_by
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: python/django/B014_safe.py

```python
from django.db import connection
from django.contrib.auth.models import User


def search(request):
    sort = request.GET.get("sort", "username")
    allowed = {
        "username": "username",
        "email": "email",
        "id": "id"
    }
    column = allowed.get(sort, "username")
    sql = "SELECT * FROM auth_user ORDER BY " + column
    return list(User.objects.raw(sql))

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M007

- tool: Semgrep
- mode: tuned
- case_id: B118
- language: JavaScript
- framework: Knex.js
- pattern: indirect_data_flow
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: javascript/knex/B118_safe.js

```javascript
async function runQuery(req, knex) {
function buildQuery(value) {
        return {
            sql: "SELECT * FROM users WHERE email = ?",
            bindings: [value]
        };
    }
    const query = buildQuery(req.query.email);
    return knex.raw(query.sql, query.bindings);
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M008

- tool: Semgrep
- mode: tuned
- case_id: B132
- language: Java
- framework: Hibernate
- pattern: order_by
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: java/hibernate/B132_safe.java

```java
import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B132_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String sort = request.getParameter("sort");
        String column = java.util.List.of("name", "price", "id")
            .contains(sort) ? sort : "id";
        return session.createNativeQuery(
            "SELECT * FROM products ORDER BY " + column
        ).getResultList();
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M009

- tool: Semgrep
- mode: tuned
- case_id: B055
- language: Python
- framework: SQLAlchemy
- pattern: conditional_query
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: python/sqlalchemy/B055_unsafe.py

```python
from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    name = request.args.get("name", "")
    city = request.args.get("city", "")
    sql = "SELECT * FROM customers WHERE 1=1"
    if name:
        sql += f" AND name = '{name}'"
    if city:
        sql += f" AND city = '{city}'"
    return session.execute(text(sql)).fetchall()

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M010

- tool: Semgrep
- mode: tuned
- case_id: B109
- language: JavaScript
- framework: Knex.js
- pattern: update_query
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: javascript/knex/B109_unsafe.js

```javascript
async function runQuery(req, knex) {
const status = req.body.status;
    return knex.raw(
        `UPDATE orders SET status = '${status}' WHERE id = 1`
    );
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M011

- tool: Semgrep
- mode: tuned
- case_id: B153
- language: Java
- framework: Spring JDBC
- pattern: string_interpolation
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: java/spring_jdbc/B153_unsafe.java

```java
import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B153_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String city = request.getParameter("city");
        String sql = "SELECT * FROM customers WHERE city = '%s'"
            .formatted(city);
        return jdbc.queryForList(sql);
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M012

- tool: Opengrep
- mode: default
- case_id: B060
- language: Python
- framework: SQLAlchemy
- pattern: input_validation
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: python/sqlalchemy/B060_safe.py

```python
from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    value = request.args.get("id", "")
    try:
        product_id = int(value)
    except ValueError:
        return []
    sql = "SELECT * FROM products WHERE id = " + str(product_id)
    return session.execute(text(sql)).fetchall()

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M013

- tool: Opengrep
- mode: default
- case_id: B088
- language: JavaScript
- framework: Sequelize
- pattern: indirect_data_flow
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: javascript/sequelize/B088_safe.js

```javascript
const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
function buildQuery(value) {
        return {
            sql: "SELECT * FROM users WHERE email = :email",
            options: { replacements: { email: value } }
        };
    }
    const query = buildQuery(req.query.email);
    return sequelize.query(query.sql, query.options);
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M014

- tool: Opengrep
- mode: default
- case_id: B011
- language: Python
- framework: Django
- pattern: dynamic_where
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: python/django/B011_unsafe.py

```python
from django.db import connection
from django.contrib.auth.models import User


def search(request):
    country = request.GET.get("country", "")
    sql = "SELECT * FROM customers"
    if country:
        sql += " WHERE country = '" + country + "'"
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M015

- tool: Opengrep
- mode: default
- case_id: B065
- language: JavaScript
- framework: Sequelize
- pattern: string_formatting
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: javascript/sequelize/B065_unsafe.js

```javascript
const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const name = req.query.name;
    const sql = "SELECT * FROM products WHERE name = 'VALUE'"
        .replace("VALUE", () => name);
    return sequelize.query(sql);
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M016

- tool: Opengrep
- mode: default
- case_id: B125
- language: Java
- framework: Hibernate
- pattern: string_formatting
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: java/hibernate/B125_unsafe.java

```java
import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B125_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String name = request.getParameter("name");
        String sql = String.format(
            "SELECT * FROM products WHERE name = '%s'", name
        );
        return session.createNativeQuery(sql).getResultList();
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M017

- tool: Opengrep
- mode: tuned
- case_id: B014
- language: Python
- framework: Django
- pattern: dynamic_order_by
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: python/django/B014_safe.py

```python
from django.db import connection
from django.contrib.auth.models import User


def search(request):
    sort = request.GET.get("sort", "username")
    allowed = {
        "username": "username",
        "email": "email",
        "id": "id"
    }
    column = allowed.get(sort, "username")
    sql = "SELECT * FROM auth_user ORDER BY " + column
    return list(User.objects.raw(sql))

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M018

- tool: Opengrep
- mode: tuned
- case_id: B118
- language: JavaScript
- framework: Knex.js
- pattern: indirect_data_flow
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: javascript/knex/B118_safe.js

```javascript
async function runQuery(req, knex) {
function buildQuery(value) {
        return {
            sql: "SELECT * FROM users WHERE email = ?",
            bindings: [value]
        };
    }
    const query = buildQuery(req.query.email);
    return knex.raw(query.sql, query.bindings);
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M019

- tool: Opengrep
- mode: tuned
- case_id: B132
- language: Java
- framework: Hibernate
- pattern: order_by
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: java/hibernate/B132_safe.java

```java
import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B132_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String sort = request.getParameter("sort");
        String column = java.util.List.of("name", "price", "id")
            .contains(sort) ? sort : "id";
        return session.createNativeQuery(
            "SELECT * FROM products ORDER BY " + column
        ).getResultList();
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M020

- tool: Opengrep
- mode: tuned
- case_id: B047
- language: Python
- framework: SQLAlchemy
- pattern: dynamic_column_name
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: python/sqlalchemy/B047_unsafe.py

```python
from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    field = request.args.get("field", "email")
    sql = "SELECT " + field + " FROM users"
    return session.execute(text(sql)).fetchall()

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M021

- tool: Opengrep
- mode: tuned
- case_id: B073
- language: JavaScript
- framework: Sequelize
- pattern: dynamic_column
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: javascript/sequelize/B073_unsafe.js

```javascript
const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const field = req.query.field;
    return sequelize.query(
        `SELECT ${field} FROM customers`
    );
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M022

- tool: Opengrep
- mode: tuned
- case_id: B175
- language: Java
- framework: Spring JDBC
- pattern: conditional_query
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: java/spring_jdbc/B175_unsafe.java

```java
import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B175_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String category = request.getParameter("category");
        String sql = "SELECT * FROM products";

        if (category != null) {
            sql += " WHERE category = '" + category + "'";
        }

        return jdbc.queryForList(sql);
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M023

- tool: SonarQube
- mode: default
- case_id: B016
- language: Python
- framework: Django
- pattern: dynamic_table_name
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: python/django/B016_safe.py

```python
from django.db import connection
from django.contrib.auth.models import User


def search(request):
    table = request.GET.get("table", "products")
    allowed = {
        "products": "products",
        "categories": "categories"
    }
    selected = allowed.get(table, "products")
    sql = "SELECT * FROM " + selected
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M024

- tool: SonarQube
- mode: default
- case_id: B168
- language: Java
- framework: Spring JDBC
- pattern: in_clause
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: java/spring_jdbc/B168_safe.java

```java
import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B168_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String ids = request.getParameter("ids");

        Object[] values = java.util.Arrays.stream(ids.split(","))
            .map(Long::parseLong)
            .toArray();

        String placeholders = String.join(
            ",", java.util.Collections.nCopies(values.length, "?")
        );

        return jdbc.queryForList(
            "SELECT * FROM products WHERE id IN (" +
            placeholders + ")", values
        );
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M025

- tool: SonarQube
- mode: default
- case_id: B049
- language: Python
- framework: SQLAlchemy
- pattern: like_query
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: python/sqlalchemy/B049_unsafe.py

```python
from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    term = request.args.get("term", "")
    sql = f"SELECT * FROM products WHERE name LIKE '%{term}%'"
    return session.execute(text(sql)).fetchall()

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M026

- tool: SonarQube
- mode: default
- case_id: B077
- language: JavaScript
- framework: Sequelize
- pattern: in_clause
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: javascript/sequelize/B077_unsafe.js

```javascript
const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const ids = req.query.ids;
    return sequelize.query(
        `SELECT * FROM products WHERE id IN (${ids})`
    );
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M027

- tool: SonarQube
- mode: default
- case_id: B121
- language: Java
- framework: Hibernate
- pattern: string_concatenation
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: java/hibernate/B121_unsafe.java

```java
import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B121_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String email = request.getParameter("email");
        String sql = "SELECT * FROM users WHERE email = '" + email + "'";
        return session.createNativeQuery(sql).getResultList();
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M028

- tool: SonarQube
- mode: tuned
- case_id: B016
- language: Python
- framework: Django
- pattern: dynamic_table_name
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: python/django/B016_safe.py

```python
from django.db import connection
from django.contrib.auth.models import User


def search(request):
    table = request.GET.get("table", "products")
    allowed = {
        "products": "products",
        "categories": "categories"
    }
    selected = allowed.get(table, "products")
    sql = "SELECT * FROM " + selected
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M029

- tool: SonarQube
- mode: tuned
- case_id: B168
- language: Java
- framework: Spring JDBC
- pattern: in_clause
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: java/spring_jdbc/B168_safe.java

```java
import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B168_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String ids = request.getParameter("ids");

        Object[] values = java.util.Arrays.stream(ids.split(","))
            .map(Long::parseLong)
            .toArray();

        String placeholders = String.join(
            ",", java.util.Collections.nCopies(values.length, "?")
        );

        return jdbc.queryForList(
            "SELECT * FROM products WHERE id IN (" +
            placeholders + ")", values
        );
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M030

- tool: SonarQube
- mode: tuned
- case_id: B033
- language: Python
- framework: SQLAlchemy
- pattern: string_interpolation
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: python/sqlalchemy/B033_unsafe.py

```python
from sqlalchemy import text, select, table, column, bindparam


def search(request, session):
    name = request.form.get("name", "")
    sql = f"SELECT * FROM customers WHERE name = '{name}'"
    return session.execute(text(sql)).fetchall()

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M031

- tool: SonarQube
- mode: tuned
- case_id: B077
- language: JavaScript
- framework: Sequelize
- pattern: in_clause
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: javascript/sequelize/B077_unsafe.js

```javascript
const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const ids = req.query.ids;
    return sequelize.query(
        `SELECT * FROM products WHERE id IN (${ids})`
    );
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M032

- tool: SonarQube
- mode: tuned
- case_id: B129
- language: Java
- framework: Hibernate
- pattern: like_query
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: java/hibernate/B129_unsafe.java

```java
import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B129_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String keyword = request.getParameter("keyword");
        String sql = "SELECT * FROM products WHERE name LIKE '%"
            + keyword + "%'";
        return session.createNativeQuery(sql).getResultList();
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M033

- tool: Joern
- mode: baseline
- case_id: B014
- language: Python
- framework: Django
- pattern: dynamic_order_by
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: python/django/B014_safe.py

```python
from django.db import connection
from django.contrib.auth.models import User


def search(request):
    sort = request.GET.get("sort", "username")
    allowed = {
        "username": "username",
        "email": "email",
        "id": "id"
    }
    column = allowed.get(sort, "username")
    sql = "SELECT * FROM auth_user ORDER BY " + column
    return list(User.objects.raw(sql))

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M034

- tool: Joern
- mode: baseline
- case_id: B120
- language: JavaScript
- framework: Knex.js
- pattern: input_validation
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: javascript/knex/B120_safe.js

```javascript
async function runQuery(req, knex) {
const id = String(req.query.id);
    if (!/^[0-9]{1,9}$/.test(id)) {
        throw new Error("Invalid input");
    }
    return knex.raw(
        "SELECT * FROM orders WHERE id = " + Number(id)
    );
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M035

- tool: Joern
- mode: baseline
- case_id: B164
- language: Java
- framework: Spring JDBC
- pattern: dynamic_column
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: java/spring_jdbc/B164_safe.java

```java
import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B164_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String field = request.getParameter("field");
        String column = java.util.List.of("id", "name", "email")
            .contains(field) ? field : "id";

        return jdbc.queryForList(
            "SELECT " + column + " FROM customers"
        );
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M036

- tool: Joern
- mode: baseline
- case_id: B007
- language: Python
- framework: Django
- pattern: positional_parameters
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: python/django/B007_unsafe.py

```python
from django.db import connection
from django.contrib.auth.models import User


def search(request):
    status = request.GET.get("status", "")
    sql = "SELECT * FROM orders WHERE status = '%s'" % status
    with connection.cursor() as cursor:
        cursor.execute(sql)
        return cursor.fetchall()

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M037

- tool: Joern
- mode: baseline
- case_id: B079
- language: JavaScript
- framework: Sequelize
- pattern: update_query
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: javascript/sequelize/B079_unsafe.js

```javascript
const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const status = req.body.status;
    return sequelize.query(
        `UPDATE orders SET status = '${status}' WHERE id = 1`
    );
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M038

- tool: Joern
- mode: baseline
- case_id: B171
- language: Java
- framework: Spring JDBC
- pattern: delete_query
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: java/spring_jdbc/B171_unsafe.java

```java
import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B171_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String id = request.getParameter("id");
        return jdbc.update(
            "DELETE FROM orders WHERE id = " + id
        );
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M039

- tool: Joern
- mode: tuned
- case_id: B074
- language: JavaScript
- framework: Sequelize
- pattern: dynamic_column
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: javascript/sequelize/B074_safe.js

```javascript
const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const field = req.query.field;
    const column = ["id", "name", "email"].includes(field)
        ? field : "id";
    return sequelize.query(
        `SELECT ${column} FROM customers`
    );
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M040

- tool: Joern
- mode: tuned
- case_id: B164
- language: Java
- framework: Spring JDBC
- pattern: dynamic_column
- ground_truth: safe
- prediction: unsafe
- classification: FP
- file_path: java/spring_jdbc/B164_safe.java

```java
import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B164_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String field = request.getParameter("field");
        String column = java.util.List.of("id", "name", "email")
            .contains(field) ? field : "id";

        return jdbc.queryForList(
            "SELECT " + column + " FROM customers"
        );
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M041

- tool: Joern
- mode: tuned
- case_id: B025
- language: Python
- framework: Django
- pattern: conditional_query
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: python/django/B025_unsafe.py

```python
from django.db import connection
from django.contrib.auth.models import User


def search(request):
    email = request.GET.get("email", "")
    username = request.GET.get("username", "")
    sql = "SELECT * FROM auth_user WHERE 1=1"
    if email:
        sql += f" AND email = '{email}'"
    if username:
        sql += f" AND username = '{username}'"
    return list(User.objects.raw(sql))

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M042

- tool: Joern
- mode: tuned
- case_id: B115
- language: JavaScript
- framework: Knex.js
- pattern: conditional_query
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: javascript/knex/B115_unsafe.js

```javascript
async function runQuery(req, knex) {
const category = req.query.category;
    let sql = "SELECT * FROM products";
    if (category) {
        sql += " WHERE category = '" + category + "'";
    }
    return knex.raw(sql);
}

module.exports = runQuery;

```

Review status: pending

Root cause: pending

Evidence: pending

---

## M043

- tool: Joern
- mode: tuned
- case_id: B143
- language: Java
- framework: Hibernate
- pattern: query_builder
- ground_truth: unsafe
- prediction: safe
- classification: FN
- file_path: java/hibernate/B143_unsafe.java

```java
import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B143_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String email = request.getParameter("email");
        return session.createQuery(
            "FROM User WHERE email = '" + email + "'"
        ).getResultList();
    }
}

```

Review status: pending

Root cause: pending

Evidence: pending

---

