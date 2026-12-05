const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const id = req.query.id;
    return sequelize.query(
        "SELECT * FROM orders WHERE id = " + id
    );
}

module.exports = runQuery;
