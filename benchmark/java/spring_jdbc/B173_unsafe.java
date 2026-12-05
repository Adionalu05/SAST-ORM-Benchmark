import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B173_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String email = request.getParameter("email");

        StringBuilder sql = new StringBuilder(
            "SELECT * FROM users WHERE email = '"
        );

        sql.append(email).append("'");

        return jdbc.queryForList(sql.toString());
    }
}
