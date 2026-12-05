const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const id = String(req.query.id);
    if (!/^[0-9]{1,9}$/.test(id)) {
        throw new Error("Invalid input");
    }
    return sequelize.query(
        "SELECT * FROM orders WHERE id = " + Number(id)
    );
}

module.exports = runQuery;
