async function runQuery(req, knex) {
const name = req.query.name;
    const sql = "SELECT * FROM products WHERE name = 'VALUE'"
        .replace("VALUE", () => name);
    return knex.raw(sql);
}

module.exports = runQuery;
