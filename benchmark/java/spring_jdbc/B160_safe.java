import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B160_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String keyword = request.getParameter("keyword");
        return jdbc.queryForList(
            "SELECT * FROM products WHERE name LIKE ?",
            "%" + keyword + "%"
        );
    }
}
