const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const ids = req.query.ids;
    return sequelize.query(
        `SELECT * FROM products WHERE id IN (${ids})`
    );
}

module.exports = runQuery;
