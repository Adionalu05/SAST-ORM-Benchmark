async function searchUser(req, knex) {
    const username = req.query.username || "";

    const query = `SELECT * FROM users WHERE username = '${username}'`;

    const users = await knex.raw(query);

    return users;
}

module.exports = searchUser;
