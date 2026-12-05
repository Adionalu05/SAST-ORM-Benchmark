const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const field = req.query.field;
    const column = ["id", "name", "email"].includes(field)
        ? field : "id";
    return sequelize.query(
        `SELECT ${column} FROM customers`
    );
}

module.exports = runQuery;
