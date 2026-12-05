import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B167_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String ids = request.getParameter("ids");
        return jdbc.queryForList(
            "SELECT * FROM products WHERE id IN (" + ids + ")"
        );
    }
}
