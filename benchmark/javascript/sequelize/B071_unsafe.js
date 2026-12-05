const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const sort = req.query.sort;
    return sequelize.query(
        "SELECT * FROM products ORDER BY " + sort
    );
}

module.exports = runQuery;
