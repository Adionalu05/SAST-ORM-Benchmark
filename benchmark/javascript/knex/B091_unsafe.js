async function runQuery(req, knex) {
const email = req.query.email;
    const sql = "SELECT * FROM users WHERE email = '" + email + "'";
    return knex.raw(sql);
}

module.exports = runQuery;
