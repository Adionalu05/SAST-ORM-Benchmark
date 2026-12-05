async function runQuery(req, knex) {
const email = req.query.email;
    return knex.raw(
        "SELECT * FROM users WHERE email = ?",
        [email]
    );
}

module.exports = runQuery;
