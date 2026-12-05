async function runQuery(req, knex) {
const keyword = req.query.keyword;
    return knex.raw(
        `SELECT * FROM products WHERE name LIKE '%${keyword}%'`
    );
}

module.exports = runQuery;
