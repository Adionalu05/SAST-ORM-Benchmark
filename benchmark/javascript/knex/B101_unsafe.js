async function runQuery(req, knex) {
const sort = req.query.sort;
    return knex("products").orderByRaw(sort);
}

module.exports = runQuery;
