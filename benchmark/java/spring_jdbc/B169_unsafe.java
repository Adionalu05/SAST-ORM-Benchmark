import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B169_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String status = request.getParameter("status");
        return jdbc.update(
            "UPDATE orders SET status = '" + status + "' WHERE id = 1"
        );
    }
}
