import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B156_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String name = request.getParameter("name");
        return jdbc.queryForList(
            "SELECT * FROM products WHERE name = ?", name
        );
    }
}
