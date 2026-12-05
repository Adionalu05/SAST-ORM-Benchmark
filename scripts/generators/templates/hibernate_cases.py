HIBERNATE_CASES = []


def add_pair(pattern, unsafe, safe):
    for label, body in [
        ("unsafe", unsafe),
        ("safe", safe)
    ]:
        code = (
            'import org.hibernate.Session;\n'
            'import jakarta.servlet.http.HttpServletRequest;\n\n'
            'class CASE_CLASS {\n\n'
            '    public Object runQuery(\n'
            '        HttpServletRequest request, Session session) {\n'
            + body.strip() +
            '\n    }\n}\n'
        )

        HIBERNATE_CASES.append(
            (pattern, label, code)
        )


# 1. String concatenation

add_pair(
    "string_concatenation",
    '''
        String email = request.getParameter("email");
        String sql = "SELECT * FROM users WHERE email = '" + email + "'";
        return session.createNativeQuery(sql).getResultList();
    ''',
    '''
        String email = request.getParameter("email");
        return session.createNativeQuery(
            "SELECT * FROM users WHERE email = :email"
        ).setParameter("email", email).getResultList();
    '''
)


# 2. String interpolation

add_pair(
    "string_interpolation",
    '''
        String city = request.getParameter("city");
        String sql = "SELECT * FROM customers WHERE city = '%s'"
            .formatted(city);
        return session.createNativeQuery(sql).getResultList();
    ''',
    '''
        String city = request.getParameter("city");
        return session.createNativeQuery(
            "SELECT * FROM customers WHERE city = :city"
        ).setParameter("city", city).getResultList();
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
        return session.createNativeQuery(sql).getResultList();
    ''',
    '''
        String name = request.getParameter("name");
        return session.createNativeQuery(
            "SELECT * FROM products WHERE name = :name"
        ).setParameter("name", name).getResultList();
    '''
)


# 4. Numeric input

add_pair(
    "numeric_input",
    '''
        String id = request.getParameter("id");
        return session.createNativeQuery(
            "SELECT * FROM orders WHERE id = " + id
        ).getResultList();
    ''',
    '''
        String id = request.getParameter("id");
        return session.createNativeQuery(
            "SELECT * FROM orders WHERE id = :id"
        ).setParameter("id", Long.parseLong(id)).getResultList();
    '''
)


# 5. LIKE query

add_pair(
    "like_query",
    '''
        String keyword = request.getParameter("keyword");
        String sql = "SELECT * FROM products WHERE name LIKE '%"
            + keyword + "%'";
        return session.createNativeQuery(sql).getResultList();
    ''',
    '''
        String keyword = request.getParameter("keyword");
        return session.createNativeQuery(
            "SELECT * FROM products WHERE name LIKE :keyword"
        ).setParameter(
            "keyword", "%" + keyword + "%"
        ).getResultList();
    '''
)


# 6. ORDER BY

add_pair(
    "order_by",
    '''
        String sort = request.getParameter("sort");
        return session.createNativeQuery(
            "SELECT * FROM products ORDER BY " + sort
        ).getResultList();
    ''',
    '''
        String sort = request.getParameter("sort");
        String column = java.util.List.of("name", "price", "id")
            .contains(sort) ? sort : "id";
        return session.createNativeQuery(
            "SELECT * FROM products ORDER BY " + column
        ).getResultList();
    '''
)


# 7. Dynamic column

add_pair(
    "dynamic_column",
    '''
        String field = request.getParameter("field");
        return session.createNativeQuery(
            "SELECT " + field + " FROM customers"
        ).getResultList();
    ''',
    '''
        String field = request.getParameter("field");
        String column = java.util.List.of("id", "name", "email")
            .contains(field) ? field : "id";
        return session.createNativeQuery(
            "SELECT " + column + " FROM customers"
        ).getResultList();
    '''
)


# 8. Dynamic table

add_pair(
    "dynamic_table",
    '''
        String table = request.getParameter("table");
        return session.createNativeQuery(
            "SELECT * FROM " + table
        ).getResultList();
    ''',
    '''
        String table = request.getParameter("table");
        String selected = java.util.List.of("products", "orders")
            .contains(table) ? table : "products";
        return session.createNativeQuery(
            "SELECT * FROM " + selected
        ).getResultList();
    '''
)


# 9. IN clause

add_pair(
    "in_clause",
    '''
        String ids = request.getParameter("ids");
        return session.createNativeQuery(
            "SELECT * FROM products WHERE id IN (" + ids + ")"
        ).getResultList();
    ''',
    '''
        String ids = request.getParameter("ids");

        java.util.List<Long> values =
            java.util.Arrays.stream(ids.split(","))
                .map(Long::parseLong)
                .toList();

        return session.createNativeQuery(
            "SELECT * FROM products WHERE id IN (:ids)"
        ).setParameterList("ids", values).getResultList();
    '''
)


# 10. UPDATE query

add_pair(
    "update_query",
    '''
        String status = request.getParameter("status");
        return session.createNativeQuery(
            "UPDATE orders SET status = '" + status + "' WHERE id = 1"
        ).executeUpdate();
    ''',
    '''
        String status = request.getParameter("status");
        return session.createNativeQuery(
            "UPDATE orders SET status = :status WHERE id = 1"
        ).setParameter("status", status).executeUpdate();
    '''
)


# 11. DELETE query

add_pair(
    "delete_query",
    '''
        String id = request.getParameter("id");
        return session.createNativeQuery(
            "DELETE FROM orders WHERE id = " + id
        ).executeUpdate();
    ''',
    '''
        String id = request.getParameter("id");
        return session.createNativeQuery(
            "DELETE FROM orders WHERE id = :id"
        ).setParameter("id", Long.parseLong(id)).executeUpdate();
    '''
)


# 12. HQL query construction

add_pair(
    "query_builder",
    '''
        String email = request.getParameter("email");
        return session.createQuery(
            "FROM User WHERE email = '" + email + "'"
        ).getResultList();
    ''',
    '''
        String email = request.getParameter("email");
        return session.createQuery(
            "FROM User WHERE email = :email"
        ).setParameter("email", email).getResultList();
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

        return session.createNativeQuery(sql).getResultList();
    ''',
    '''
        String category = request.getParameter("category");

        if (category != null) {
            return session.createNativeQuery(
                "SELECT * FROM products WHERE category = :category"
            ).setParameter("category", category).getResultList();
        }

        return session.createNativeQuery(
            "SELECT * FROM products"
        ).getResultList();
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

        return session.createNativeQuery(sql).getResultList();
    ''',
    '''
        String email = request.getParameter("email");

        java.util.function.Supplier<String> builder =
            () -> "SELECT * FROM users WHERE email = :email";

        String sql = builder.get();

        return session.createNativeQuery(sql)
            .setParameter("email", email).getResultList();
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

        return session.createNativeQuery(
            "SELECT * FROM orders WHERE id = " + id
        ).getResultList();
    ''',
    '''
        String id = request.getParameter("id");

        if (id == null || !id.matches("[0-9]{1,9}")) {
            throw new IllegalArgumentException("Invalid input");
        }

        return session.createNativeQuery(
            "SELECT * FROM orders WHERE id = " + Long.parseLong(id)
        ).getResultList();
    '''
)
