async function runQuery(req, knex) {
const id = String(req.query.id);
    if (!id.length) {
        throw new Error("Invalid input");
    }
    return knex.raw(
        "SELECT * FROM orders WHERE id = " + id
    );
}

module.exports = runQuery;
