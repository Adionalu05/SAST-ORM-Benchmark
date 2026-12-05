const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const sort = req.query.sort;
    const column = ["name", "price", "id"].includes(sort)
        ? sort : "id";
    return sequelize.query(
        "SELECT * FROM products ORDER BY " + column
    );
}

module.exports = runQuery;
