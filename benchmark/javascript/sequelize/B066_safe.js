const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const name = req.query.name;
    return sequelize.query(
        "SELECT * FROM products WHERE name = ?",
        { replacements: [name] }
    );
}

module.exports = runQuery;
