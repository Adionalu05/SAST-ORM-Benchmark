import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B178_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String email = request.getParameter("email");

        java.util.function.Supplier<String> builder =
            () -> "SELECT * FROM users WHERE email = ?";

        String sql = builder.get();

        return jdbc.queryForList(sql, email);
    }
}
