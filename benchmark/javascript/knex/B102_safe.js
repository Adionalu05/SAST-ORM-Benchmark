async function runQuery(req, knex) {
const sort = req.query.sort;
    const column = ["name", "price", "id"].includes(sort)
        ? sort : "id";
    return knex("products").orderBy(column, "asc");
}

module.exports = runQuery;
