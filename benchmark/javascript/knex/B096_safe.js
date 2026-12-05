async function runQuery(req, knex) {
const name = req.query.name;
    return knex.raw(
        "SELECT * FROM products WHERE name = ?",
        [name]
    );
}

module.exports = runQuery;
