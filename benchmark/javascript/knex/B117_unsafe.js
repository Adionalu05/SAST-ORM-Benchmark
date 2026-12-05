async function runQuery(req, knex) {
function buildQuery(value) {
        return "SELECT * FROM users WHERE email = '" + value + "'";
    }
    const email = req.query.email;
    const sql = buildQuery(email);
    return knex.raw(sql);
}

module.exports = runQuery;
