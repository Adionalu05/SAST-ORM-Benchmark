import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B152_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String email = request.getParameter("email");
        return jdbc.queryForList(
            "SELECT * FROM users WHERE email = ?", email
        );
    }
}
