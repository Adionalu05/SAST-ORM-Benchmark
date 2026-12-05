const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const id = req.body.id;
    return sequelize.query(
        "DELETE FROM orders WHERE id = :id",
        { replacements: { id } }
    );
}

module.exports = runQuery;
