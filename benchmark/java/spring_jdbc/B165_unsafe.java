import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B165_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String table = request.getParameter("table");
        return jdbc.queryForList(
            "SELECT * FROM " + table
        );
    }
}
