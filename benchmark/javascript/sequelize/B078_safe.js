const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const ids = String(req.query.ids).split(",");
    return sequelize.query(
        "SELECT * FROM products WHERE id IN (:ids)",
        { replacements: { ids } }
    );
}

module.exports = runQuery;
