import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B176_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String category = request.getParameter("category");

        if (category != null) {
            return jdbc.queryForList(
                "SELECT * FROM products WHERE category = ?",
                category
            );
        }

        return jdbc.queryForList("SELECT * FROM products");
    }
}
