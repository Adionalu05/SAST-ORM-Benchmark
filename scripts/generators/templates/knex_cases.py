KNEX_CASES = []


def add_pair(pattern, unsafe, safe):
    for label, body in [
        ("unsafe", unsafe),
        ("safe", safe)
    ]:
        code = (
            'async function runQuery(req, knex) {\n'
            + body.strip() +
            '\n}\n\n'
            'module.exports = runQuery;\n'
        )

        KNEX_CASES.append(
            (pattern, label, code)
        )


# 1. String concatenation

add_pair(
    "string_concatenation",
    '''
    const email = req.query.email;
    const sql = "SELECT * FROM users WHERE email = '" + email + "'";
    return knex.raw(sql);
    ''',
    '''
    const email = req.query.email;
    return knex.raw(
        "SELECT * FROM users WHERE email = ?",
        [email]
    );
    '''
)


# 2. Template interpolation

add_pair(
    "template_interpolation",
    '''
    const city = req.query.city;
    return knex.raw(
        `SELECT * FROM customers WHERE city = '${city}'`
    );
    ''',
    '''
    const city = req.query.city;
    return knex.raw(
        "SELECT * FROM customers WHERE city = :city",
        { city }
    );
    '''
)


# 3. String formatting

add_pair(
    "string_formatting",
    '''
    const name = req.query.name;
    const sql = "SELECT * FROM products WHERE name = 'VALUE'"
        .replace("VALUE", () => name);
    return knex.raw(sql);
    ''',
    '''
    const name = req.query.name;
    return knex.raw(
        "SELECT * FROM products WHERE name = ?",
        [name]
    );
    '''
)


# 4. Numeric input

add_pair(
    "numeric_input",
    '''
    const id = req.query.id;
    return knex.raw(
        "SELECT * FROM orders WHERE id = " + id
    );
    ''',
    '''
    const id = req.query.id;
    return knex("orders").where("id", id);
    '''
)


# 5. LIKE query

add_pair(
    "like_query",
    '''
    const keyword = req.query.keyword;
    return knex.raw(
        `SELECT * FROM products WHERE name LIKE '%${keyword}%'`
    );
    ''',
    '''
    const keyword = req.query.keyword;
    return knex("products").where(
        "name", "like", "%" + keyword + "%"
    );
    '''
)


# 6. ORDER BY

add_pair(
    "order_by",
    '''
    const sort = req.query.sort;
    return knex("products").orderByRaw(sort);
    ''',
    '''
    const sort = req.query.sort;
    const column = ["name", "price", "id"].includes(sort)
        ? sort : "id";
    return knex("products").orderBy(column, "asc");
    '''
)


# 7. Dynamic column

add_pair(
    "dynamic_column",
    '''
    const field = req.query.field;
    return knex.raw(
        `SELECT ${field} FROM customers`
    );
    ''',
    '''
    const field = req.query.field;
    const column = ["id", "name", "email"].includes(field)
        ? field : "id";
    return knex("customers").select(column);
    '''
)


# 8. Dynamic table

add_pair(
    "dynamic_table",
    '''
    const table = req.query.table;
    return knex.raw(
        "SELECT * FROM " + table
    );
    ''',
    '''
    const table = req.query.table;
    const selected = ["products", "orders"].includes(table)
        ? table : "products";
    return knex(selected).select("*");
    '''
)


# 9. IN clause

add_pair(
    "in_clause",
    '''
    const ids = req.query.ids;
    return knex.raw(
        `SELECT * FROM products WHERE id IN (${ids})`
    );
    ''',
    '''
    const ids = String(req.query.ids).split(",");
    return knex("products").whereIn("id", ids);
    '''
)


# 10. UPDATE query

add_pair(
    "update_query",
    '''
    const status = req.body.status;
    return knex.raw(
        `UPDATE orders SET status = '${status}' WHERE id = 1`
    );
    ''',
    '''
    const status = req.body.status;
    return knex("orders")
        .where("id", 1)
        .update({ status });
    '''
)


# 11. DELETE query

add_pair(
    "delete_query",
    '''
    const id = req.body.id;
    return knex.raw(
        "DELETE FROM orders WHERE id = " + id
    );
    ''',
    '''
    const id = req.body.id;
    return knex("orders")
        .where("id", id)
        .del();
    '''
)


# 12. Query builder

add_pair(
    "query_builder",
    '''
    const email = req.query.email;
    return knex("users").whereRaw(
        "email = '" + email + "'"
    );
    ''',
    '''
    const email = req.query.email;
    return knex("users").whereRaw(
        "email = ?", [email]
    );
    '''
)


# 13. Conditional query

add_pair(
    "conditional_query",
    '''
    const category = req.query.category;
    let sql = "SELECT * FROM products";
    if (category) {
        sql += " WHERE category = '" + category + "'";
    }
    return knex.raw(sql);
    ''',
    '''
    const category = req.query.category;
    const query = knex("products").select("*");
    if (category) {
        query.where("category", category);
    }
    return query;
    '''
)


# 14. Indirect data flow

add_pair(
    "indirect_data_flow",
    '''
    function buildQuery(value) {
        return "SELECT * FROM users WHERE email = '" + value + "'";
    }
    const email = req.query.email;
    const sql = buildQuery(email);
    return knex.raw(sql);
    ''',
    '''
    function buildQuery(value) {
        return {
            sql: "SELECT * FROM users WHERE email = ?",
            bindings: [value]
        };
    }
    const query = buildQuery(req.query.email);
    return knex.raw(query.sql, query.bindings);
    '''
)


# 15. Input validation

add_pair(
    "input_validation",
    '''
    const id = String(req.query.id);
    if (!id.length) {
        throw new Error("Invalid input");
    }
    return knex.raw(
        "SELECT * FROM orders WHERE id = " + id
    );
    ''',
    '''
    const id = String(req.query.id);
    if (!/^[0-9]{1,9}$/.test(id)) {
        throw new Error("Invalid input");
    }
    return knex.raw(
        "SELECT * FROM orders WHERE id = " + Number(id)
    );
    '''
)
