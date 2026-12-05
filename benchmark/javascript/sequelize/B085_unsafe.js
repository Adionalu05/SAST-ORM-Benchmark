const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const category = req.query.category;
    let sql = "SELECT * FROM products";
    if (category) {
        sql += " WHERE category = '" + category + "'";
    }
    return sequelize.query(sql);
}

module.exports = runQuery;
