import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B163_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String field = request.getParameter("field");
        return jdbc.queryForList(
            "SELECT " + field + " FROM customers"
        );
    }
}
