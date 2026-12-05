const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const keyword = req.query.keyword;
    return sequelize.query(
        `SELECT * FROM products WHERE name LIKE '%${keyword}%'`
    );
}

module.exports = runQuery;
