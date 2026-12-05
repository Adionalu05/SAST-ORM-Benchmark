async function runQuery(req, knex) {
const status = req.body.status;
    return knex("orders")
        .where("id", 1)
        .update({ status });
}

module.exports = runQuery;
