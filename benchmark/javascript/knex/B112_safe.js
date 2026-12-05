async function runQuery(req, knex) {
const id = req.body.id;
    return knex("orders")
        .where("id", id)
        .del();
}

module.exports = runQuery;
