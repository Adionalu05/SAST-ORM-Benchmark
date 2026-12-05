const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const status = req.body.status;
    return sequelize.query(
        "UPDATE orders SET status = :status WHERE id = 1",
        { replacements: { status } }
    );
}

module.exports = runQuery;
