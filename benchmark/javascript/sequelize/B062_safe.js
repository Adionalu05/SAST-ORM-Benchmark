const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const email = req.query.email;
    return sequelize.query(
        "SELECT * FROM users WHERE email = :email",
        { replacements: { email } }
    );
}

module.exports = runQuery;
