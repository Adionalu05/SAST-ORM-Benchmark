import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B151_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String email = request.getParameter("email");
        String sql = "SELECT * FROM users WHERE email = '" + email + "'";
        return jdbc.queryForList(sql);
    }
}
