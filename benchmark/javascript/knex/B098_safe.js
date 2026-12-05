async function runQuery(req, knex) {
const id = req.query.id;
    return knex("orders").where("id", id);
}

module.exports = runQuery;
