import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B179_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String id = request.getParameter("id");

        if (id == null || id.isEmpty()) {
            throw new IllegalArgumentException("Invalid input");
        }

        return jdbc.queryForList(
            "SELECT * FROM orders WHERE id = " + id
        );
    }
}
