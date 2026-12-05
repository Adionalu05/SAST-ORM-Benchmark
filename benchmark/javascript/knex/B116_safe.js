async function runQuery(req, knex) {
const category = req.query.category;
    const query = knex("products").select("*");
    if (category) {
        query.where("category", category);
    }
    return query;
}

module.exports = runQuery;
