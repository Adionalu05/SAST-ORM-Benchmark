const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
function buildQuery(value) {
        return "SELECT * FROM users WHERE email = '" + value + "'";
    }
    const email = req.query.email;
    const sql = buildQuery(email);
    return sequelize.query(sql);
}

module.exports = runQuery;
