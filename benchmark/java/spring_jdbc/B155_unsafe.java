import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B155_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String name = request.getParameter("name");
        String sql = String.format(
            "SELECT * FROM products WHERE name = '%s'", name
        );
        return jdbc.queryForList(sql);
    }
}
