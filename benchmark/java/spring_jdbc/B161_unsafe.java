import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B161_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String sort = request.getParameter("sort");
        return jdbc.queryForList(
            "SELECT * FROM products ORDER BY " + sort
        );
    }
}
