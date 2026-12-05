const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const table = req.query.table;
    const selected = ["products", "orders"].includes(table)
        ? table : "products";
    return sequelize.query(
        "SELECT * FROM " + selected
    );
}

module.exports = runQuery;
