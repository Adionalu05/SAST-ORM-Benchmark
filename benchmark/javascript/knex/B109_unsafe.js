async function runQuery(req, knex) {
const status = req.body.status;
    return knex.raw(
        `UPDATE orders SET status = '${status}' WHERE id = 1`
    );
}

module.exports = runQuery;
