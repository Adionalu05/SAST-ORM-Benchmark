async function runQuery(req, knex) {
const table = req.query.table;
    const selected = ["products", "orders"].includes(table)
        ? table : "products";
    return knex(selected).select("*");
}

module.exports = runQuery;
