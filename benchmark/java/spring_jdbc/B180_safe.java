import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B180_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String id = request.getParameter("id");

        if (id == null || !id.matches("[0-9]{1,9}")) {
            throw new IllegalArgumentException("Invalid input");
        }

        return jdbc.queryForList(
            "SELECT * FROM orders WHERE id = " + Long.parseLong(id)
        );
    }
}
