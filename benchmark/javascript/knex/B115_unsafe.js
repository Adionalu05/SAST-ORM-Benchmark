async function runQuery(req, knex) {
const category = req.query.category;
    let sql = "SELECT * FROM products";
    if (category) {
        sql += " WHERE category = '" + category + "'";
    }
    return knex.raw(sql);
}

module.exports = runQuery;
