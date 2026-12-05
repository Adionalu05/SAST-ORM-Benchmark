async function runQuery(req, knex) {
function buildQuery(value) {
        return {
            sql: "SELECT * FROM users WHERE email = ?",
            bindings: [value]
        };
    }
    const query = buildQuery(req.query.email);
    return knex.raw(query.sql, query.bindings);
}

module.exports = runQuery;
