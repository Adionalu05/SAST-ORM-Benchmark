import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B172_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String id = request.getParameter("id");
        return jdbc.update(
            "DELETE FROM orders WHERE id = ?",
            Long.parseLong(id)
        );
    }
}
