async function runQuery(req, knex) {
const id = req.body.id;
    return knex.raw(
        "DELETE FROM orders WHERE id = " + id
    );
}

module.exports = runQuery;
