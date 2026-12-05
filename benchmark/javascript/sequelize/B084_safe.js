const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const email = req.query.email;
    return sequelize.models.User.findAll({
        where: { email }
    });
}

module.exports = runQuery;
