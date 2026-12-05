async function runQuery(req, knex) {
const table = req.query.table;
    return knex.raw(
        "SELECT * FROM " + table
    );
}

module.exports = runQuery;
