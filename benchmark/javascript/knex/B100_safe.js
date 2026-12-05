async function runQuery(req, knex) {
const keyword = req.query.keyword;
    return knex("products").where(
        "name", "like", "%" + keyword + "%"
    );
}

module.exports = runQuery;
