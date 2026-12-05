const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const id = String(req.query.id);
    if (!id.length) {
        throw new Error("Invalid input");
    }
    return sequelize.query(
        "SELECT * FROM orders WHERE id = " + id
    );
}

module.exports = runQuery;
