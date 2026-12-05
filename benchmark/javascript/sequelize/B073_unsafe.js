const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const field = req.query.field;
    return sequelize.query(
        `SELECT ${field} FROM customers`
    );
}

module.exports = runQuery;
