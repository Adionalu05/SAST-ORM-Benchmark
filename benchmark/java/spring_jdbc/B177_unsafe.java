import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B177_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String email = request.getParameter("email");

        java.util.function.Function<String, String> builder =
            value -> "SELECT * FROM users WHERE email = '" + value + "'";

        String sql = builder.apply(email);

        return jdbc.queryForList(sql);
    }
}
