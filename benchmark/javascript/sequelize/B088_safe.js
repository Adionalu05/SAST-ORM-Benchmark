const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
function buildQuery(value) {
        return {
            sql: "SELECT * FROM users WHERE email = :email",
            options: { replacements: { email: value } }
        };
    }
    const query = buildQuery(req.query.email);
    return sequelize.query(query.sql, query.options);
}

module.exports = runQuery;
