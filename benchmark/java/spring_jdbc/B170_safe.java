import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B170_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String status = request.getParameter("status");
        return jdbc.update(
            "UPDATE orders SET status = ? WHERE id = 1",
            status
        );
    }
}
