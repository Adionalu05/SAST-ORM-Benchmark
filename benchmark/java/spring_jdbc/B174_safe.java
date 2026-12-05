import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B174_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String email = request.getParameter("email");

        StringBuilder sql = new StringBuilder(
            "SELECT * FROM users"
        );

        sql.append(" WHERE email = ?");

        return jdbc.queryForList(sql.toString(), email);
    }
}
