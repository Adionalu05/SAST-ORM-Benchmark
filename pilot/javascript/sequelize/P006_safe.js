const { QueryTypes } = require("sequelize");

async function searchUser(req, sequelize) {
    const username = req.query.username || "";

    const query = "SELECT * FROM users WHERE username = $username";

    const users = await sequelize.query(query, {
        bind: { username: username },
        type: QueryTypes.SELECT
    });

    return users;
}

module.exports = searchUser;

