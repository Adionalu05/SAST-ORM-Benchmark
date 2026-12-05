async function runQuery(req, knex) {
const field = req.query.field;
    const column = ["id", "name", "email"].includes(field)
        ? field : "id";
    return knex("customers").select(column);
}

module.exports = runQuery;
