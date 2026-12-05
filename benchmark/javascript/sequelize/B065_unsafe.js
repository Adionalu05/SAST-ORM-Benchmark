const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const name = req.query.name;
    const sql = "SELECT * FROM products WHERE name = 'VALUE'"
        .replace("VALUE", () => name);
    return sequelize.query(sql);
}

module.exports = runQuery;
