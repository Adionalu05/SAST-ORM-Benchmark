async function runQuery(req, knex) {
const id = String(req.query.id);
    if (!/^[0-9]{1,9}$/.test(id)) {
        throw new Error("Invalid input");
    }
    return knex.raw(
        "SELECT * FROM orders WHERE id = " + Number(id)
    );
}

module.exports = runQuery;
