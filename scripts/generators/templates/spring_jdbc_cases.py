SPRING_JDBC_CASES = []


def add_pair(pattern, unsafe, safe):
    for label, body in [
        ("unsafe", unsafe),
        ("safe", safe)
    ]:
        code = (
            'import org.springframework.jdbc.core.JdbcTemplate;\n'
            'import jakarta.servlet.http.HttpServletRequest;\n\n'
            'class CASE_CLASS {\n\n'
            '    public Object runQuery(\n'
            '        HttpServletRequest request, JdbcTemplate jdbc) {\n'
            + body.strip() +
            '\n    }\n}\n'
        )

        SPRING_JDBC_CASES.append(
            (pattern, label, code)
        )


# 1. String concatenation

add_pair(
    "string_concatenation",
    '''
        String email = request.getParameter("email");
        String sql = "SELECT * FROM users WHERE email = '" + email + "'";
        return jdbc.queryForList(sql);
    ''',
    '''
        String email = request.getParameter("email");
        return jdbc.queryForList(
            "SELECT * FROM users WHERE email = ?", email
        );
    '''
)


# 2. String interpolation

add_pair(
    "string_interpolation",
    '''
        String city = request.getParameter("city");
        String sql = "SELECT * FROM customers WHERE city = '%s'"
            .formatted(city);
        return jdbc.queryForList(sql);
    ''',
    '''
        String city = request.getParameter("city");
        return jdbc.queryForList(
            "SELECT * FROM customers WHERE city = ?", city
        );
    '''
)


# 3. String formatting

add_pair(
    "string_formatting",
    '''
        String name = request.getParameter("name");
        String sql = String.format(
            "SELECT * FROM products WHERE name = '%s'", name
        );
        return jdbc.queryForList(sql);
    ''',
    '''
        String name = request.getParameter("name");
        return jdbc.queryForList(
            "SELECT * FROM products WHERE name = ?", name
        );
    '''
)


# 4. Numeric input

add_pair(
    "numeric_input",
    '''
        String id = request.getParameter("id");
        return jdbc.queryForList(
            "SELECT * FROM orders WHERE id = " + id
        );
    ''',
    '''
        String id = request.getParameter("id");
        return jdbc.queryForList(
            "SELECT * FROM orders WHERE id = ?",
            Long.parseLong(id)
        );
    '''
)


# 5. LIKE query

add_pair(
    "like_query",
    '''
        String keyword = request.getParameter("keyword");
        String sql = "SELECT * FROM products WHERE name LIKE '%"
            + keyword + "%'";
        return jdbc.queryForList(sql);
    ''',
    '''
        String keyword = request.getParameter("keyword");
        return jdbc.queryForList(
            "SELECT * FROM products WHERE name LIKE ?",
            "%" + keyword + "%"
        );
    '''
)


# 6. ORDER BY

add_pair(
    "order_by",
    '''
        String sort = request.getParameter("sort");
        return jdbc.queryForList(
            "SELECT * FROM products ORDER BY " + sort
        );
    ''',
    '''
        String sort = request.getParameter("sort");
        String column = java.util.List.of("id", "name", "price")
            .contains(sort) ? sort : "id";

        return jdbc.queryForList(
            "SELECT * FROM products ORDER BY " + column
        );
    '''
)


# 7. Dynamic column

add_pair(
    "dynamic_column",
    '''
        String field = request.getParameter("field");
        return jdbc.queryForList(
            "SELECT " + field + " FROM customers"
        );
    ''',
    '''
        String field = request.getParameter("field");
        String column = java.util.List.of("id", "name", "email")
            .contains(field) ? field : "id";

        return jdbc.queryForList(
            "SELECT " + column + " FROM customers"
        );
    '''
)


# 8. Dynamic table

add_pair(
    "dynamic_table",
    '''
        String table = request.getParameter("table");
        return jdbc.queryForList(
            "SELECT * FROM " + table
        );
    ''',
    '''
        String table = request.getParameter("table");
        String selected = java.util.List.of("products", "orders")
            .contains(table) ? table : "products";

        return jdbc.queryForList(
            "SELECT * FROM " + selected
        );
    '''
)


# 9. IN clause

add_pair(
    "in_clause",
    '''
        String ids = request.getParameter("ids");
        return jdbc.queryForList(
            "SELECT * FROM products WHERE id IN (" + ids + ")"
        );
    ''',
    '''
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
    '''
)


# 10. UPDATE query

add_pair(
    "update_query",
    '''
        String status = request.getParameter("status");
        return jdbc.update(
            "UPDATE orders SET status = '" + status + "' WHERE id = 1"
        );
    ''',
    '''
        String status = request.getParameter("status");
        return jdbc.update(
            "UPDATE orders SET status = ? WHERE id = 1",
            status
        );
    '''
)


# 11. DELETE query

add_pair(
    "delete_query",
    '''
        String id = request.getParameter("id");
        return jdbc.update(
            "DELETE FROM orders WHERE id = " + id
        );
    ''',
    '''
        String id = request.getParameter("id");
        return jdbc.update(
            "DELETE FROM orders WHERE id = ?",
            Long.parseLong(id)
        );
    '''
)


# 12. Programmatic query construction

add_pair(
    "query_builder",
    '''
        String email = request.getParameter("email");

        StringBuilder sql = new StringBuilder(
            "SELECT * FROM users WHERE email = '"
        );

        sql.append(email).append("'");

        return jdbc.queryForList(sql.toString());
    ''',
    '''
        String email = request.getParameter("email");

        StringBuilder sql = new StringBuilder(
            "SELECT * FROM users"
        );

        sql.append(" WHERE email = ?");

        return jdbc.queryForList(sql.toString(), email);
    '''
)


# 13. Conditional query

add_pair(
    "conditional_query",
    '''
        String category = request.getParameter("category");
        String sql = "SELECT * FROM products";

        if (category != null) {
            sql += " WHERE category = '" + category + "'";
        }

        return jdbc.queryForList(sql);
    ''',
    '''
        String category = request.getParameter("category");

        if (category != null) {
            return jdbc.queryForList(
                "SELECT * FROM products WHERE category = ?",
                category
            );
        }

        return jdbc.queryForList("SELECT * FROM products");
    '''
)


# 14. Indirect data flow

add_pair(
    "indirect_data_flow",
    '''
        String email = request.getParameter("email");

        java.util.function.Function<String, String> builder =
            value -> "SELECT * FROM users WHERE email = '" + value + "'";

        String sql = builder.apply(email);

        return jdbc.queryForList(sql);
    ''',
    '''
        String email = request.getParameter("email");

        java.util.function.Supplier<String> builder =
            () -> "SELECT * FROM users WHERE email = ?";

        String sql = builder.get();

        return jdbc.queryForList(sql, email);
    '''
)


# 15. Input validation

add_pair(
    "input_validation",
    '''
        String id = request.getParameter("id");

        if (id == null || id.isEmpty()) {
            throw new IllegalArgumentException("Invalid input");
        }

        return jdbc.queryForList(
            "SELECT * FROM orders WHERE id = " + id
        );
    ''',
    '''
        String id = request.getParameter("id");

        if (id == null || !id.matches("[0-9]{1,9}")) {
            throw new IllegalArgumentException("Invalid input");
        }

        return jdbc.queryForList(
            "SELECT * FROM orders WHERE id = " + Long.parseLong(id)
        );
    '''
)
