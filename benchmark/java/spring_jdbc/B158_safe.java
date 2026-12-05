import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B158_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String id = request.getParameter("id");
        return jdbc.queryForList(
            "SELECT * FROM orders WHERE id = ?",
            Long.parseLong(id)
        );
    }
}
