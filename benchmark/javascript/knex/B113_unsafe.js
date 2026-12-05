async function runQuery(req, knex) {
const email = req.query.email;
    return knex("users").whereRaw(
        "email = '" + email + "'"
    );
}

module.exports = runQuery;
