async function runQuery(req, knex) {
const city = req.query.city;
    return knex.raw(
        "SELECT * FROM customers WHERE city = :city",
        { city }
    );
}

module.exports = runQuery;
