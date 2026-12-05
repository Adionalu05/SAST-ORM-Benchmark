async function runQuery(req, knex) {
const ids = String(req.query.ids).split(",");
    return knex("products").whereIn("id", ids);
}

module.exports = runQuery;
