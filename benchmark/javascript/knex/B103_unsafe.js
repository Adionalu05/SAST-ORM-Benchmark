async function runQuery(req, knex) {
const field = req.query.field;
    return knex.raw(
        `SELECT ${field} FROM customers`
    );
}

module.exports = runQuery;
