import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B154_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String city = request.getParameter("city");
        return jdbc.queryForList(
            "SELECT * FROM customers WHERE city = ?", city
        );
    }
}
