const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const city = req.query.city;
    return sequelize.query(
        "SELECT * FROM customers WHERE city = $city",
        { bind: { city } }
    );
}

module.exports = runQuery;
