async function runQuery(req, knex) {
const ids = req.query.ids;
    return knex.raw(
        `SELECT * FROM products WHERE id IN (${ids})`
    );
}

module.exports = runQuery;
