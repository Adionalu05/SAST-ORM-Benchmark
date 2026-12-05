async function runQuery(req, knex) {
const id = req.query.id;
    return knex.raw(
        "SELECT * FROM orders WHERE id = " + id
    );
}

module.exports = runQuery;
