SEQUELIZE_CASES = []


def add_pair(pattern, unsafe, safe):
    for label, body in [
        ("unsafe", unsafe),
        ("safe", safe)
    ]:
        code = (
            'const { QueryTypes } = require("sequelize");\n\n'
            'async function runQuery(req, sequelize) {\n'
            + body.strip() +
            '\n}\n\n'
            'module.exports = runQuery;\n'
        )

        SEQUELIZE_CASES.append(
            (pattern, label, code)
        )


# 1. String concatenation

add_pair(
    "string_concatenation",
    '''
    const email = req.query.email;
    const sql = "SELECT * FROM users WHERE email = '" + email + "'";
    return sequelize.query(sql);
    ''',
    '''
    const email = req.query.email;
    return sequelize.query(
        "SELECT * FROM users WHERE email = :email",
        { replacements: { email } }
    );
    '''
)


# 2. Template interpolation

add_pair(
    "template_interpolation",
    '''
    const city = req.query.city;
    return sequelize.query(
        `SELECT * FROM customers WHERE city = '${city}'`
    );
    ''',
    '''
    const city = req.query.city;
    return sequelize.query(
        "SELECT * FROM customers WHERE city = $city",
        { bind: { city } }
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
    return sequelize.query(sql);
    ''',
    '''
    const name = req.query.name;
    return sequelize.query(
        "SELECT * FROM products WHERE name = ?",
        { replacements: [name] }
    );
    '''
)


# 4. Numeric input

add_pair(
    "numeric_input",
    '''
    const id = req.query.id;
    return sequelize.query(
        "SELECT * FROM orders WHERE id = " + id
    );
    ''',
    '''
    const id = req.query.id;
    return sequelize.query(
        "SELECT * FROM orders WHERE id = :id",
        { replacements: { id } }
    );
    '''
)


# 5. LIKE query

add_pair(
    "like_query",
    '''
    const keyword = req.query.keyword;
    return sequelize.query(
        `SELECT * FROM products WHERE name LIKE '%${keyword}%'`
    );
    ''',
    '''
    const keyword = req.query.keyword;
    return sequelize.query(
        "SELECT * FROM products WHERE name LIKE :keyword",
        { replacements: { keyword: "%" + keyword + "%" } }
    );
    '''
)


# 6. ORDER BY

add_pair(
    "order_by",
    '''
    const sort = req.query.sort;
    return sequelize.query(
        "SELECT * FROM products ORDER BY " + sort
    );
    ''',
    '''
    const sort = req.query.sort;
    const column = ["name", "price", "id"].includes(sort)
        ? sort : "id";
    return sequelize.query(
        "SELECT * FROM products ORDER BY " + column
    );
    '''
)


# 7. Dynamic column

add_pair(
    "dynamic_column",
    '''
    const field = req.query.field;
    return sequelize.query(
        `SELECT ${field} FROM customers`
    );
    ''',
    '''
    const field = req.query.field;
    const column = ["id", "name", "email"].includes(field)
        ? field : "id";
    return sequelize.query(
        `SELECT ${column} FROM customers`
    );
    '''
)


# 8. Dynamic table

add_pair(
    "dynamic_table",
    '''
    const table = req.query.table;
    return sequelize.query(
        "SELECT * FROM " + table
    );
    ''',
    '''
    const table = req.query.table;
    const selected = ["products", "orders"].includes(table)
        ? table : "products";
    return sequelize.query(
        "SELECT * FROM " + selected
    );
    '''
)


# 9. IN clause

add_pair(
    "in_clause",
    '''
    const ids = req.query.ids;
    return sequelize.query(
        `SELECT * FROM products WHERE id IN (${ids})`
    );
    ''',
    '''
    const ids = String(req.query.ids).split(",");
    return sequelize.query(
        "SELECT * FROM products WHERE id IN (:ids)",
        { replacements: { ids } }
    );
    '''
)


# 10. UPDATE query

add_pair(
    "update_query",
    '''
    const status = req.body.status;
    return sequelize.query(
        `UPDATE orders SET status = '${status}' WHERE id = 1`
    );
    ''',
    '''
    const status = req.body.status;
    return sequelize.query(
        "UPDATE orders SET status = :status WHERE id = 1",
        { replacements: { status } }
    );
    '''
)


# 11. DELETE query

add_pair(
    "delete_query",
    '''
    const id = req.body.id;
    return sequelize.query(
        "DELETE FROM orders WHERE id = " + id
    );
    ''',
    '''
    const id = req.body.id;
    return sequelize.query(
        "DELETE FROM orders WHERE id = :id",
        { replacements: { id } }
    );
    '''
)


# 12. ORM query construction

add_pair(
    "query_builder",
    '''
    const { literal } = require("sequelize");
    const email = req.query.email;
    return sequelize.models.User.findAll({
        where: literal("email = '" + email + "'")
    });
    ''',
    '''
    const email = req.query.email;
    return sequelize.models.User.findAll({
        where: { email }
    });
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
    return sequelize.query(sql);
    ''',
    '''
    const category = req.query.category;
    if (category) {
        return sequelize.query(
            "SELECT * FROM products WHERE category = :category",
            { replacements: { category } }
        );
    }
    return sequelize.query("SELECT * FROM products");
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
    return sequelize.query(sql);
    ''',
    '''
    function buildQuery(value) {
        return {
            sql: "SELECT * FROM users WHERE email = :email",
            options: { replacements: { email: value } }
        };
    }
    const query = buildQuery(req.query.email);
    return sequelize.query(query.sql, query.options);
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
    return sequelize.query(
        "SELECT * FROM orders WHERE id = " + id
    );
    ''',
    '''
    const id = String(req.query.id);
    if (!/^[0-9]{1,9}$/.test(id)) {
        throw new Error("Invalid input");
    }
    return sequelize.query(
        "SELECT * FROM orders WHERE id = " + Number(id)
    );
    '''
)
