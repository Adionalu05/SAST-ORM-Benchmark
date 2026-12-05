const { QueryTypes } = require("sequelize");

async function runQuery(req, sequelize) {
const { literal } = require("sequelize");
    const email = req.query.email;
    return sequelize.models.User.findAll({
        where: literal("email = '" + email + "'")
    });
}

module.exports = runQuery;
