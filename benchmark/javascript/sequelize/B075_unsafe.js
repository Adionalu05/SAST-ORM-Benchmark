const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const table = req.query.table;
    return sequelize.query(
        "SELECT * FROM " + table
    );
}

module.exports = runQuery;
