const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const email = req.query.email;
    const sql = "SELECT * FROM users WHERE email = '" + email + "'";
    return sequelize.query(sql);
}

module.exports = runQuery;
