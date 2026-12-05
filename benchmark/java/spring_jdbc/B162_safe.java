import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B162_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String sort = request.getParameter("sort");
        String column = java.util.List.of("id", "name", "price")
            .contains(sort) ? sort : "id";

        return jdbc.queryForList(
            "SELECT * FROM products ORDER BY " + column
        );
    }
}
