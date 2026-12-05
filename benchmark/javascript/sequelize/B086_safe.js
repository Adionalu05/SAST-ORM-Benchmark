const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const category = req.query.category;
    if (category) {
        return sequelize.query(
            "SELECT * FROM products WHERE category = :category",
            { replacements: { category } }
        );
    }
    return sequelize.query("SELECT * FROM products");
}

module.exports = runQuery;
