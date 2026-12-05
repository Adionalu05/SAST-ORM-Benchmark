import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B153_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String city = request.getParameter("city");
        String sql = "SELECT * FROM customers WHERE city = '%s'"
            .formatted(city);
        return jdbc.queryForList(sql);
    }
}
