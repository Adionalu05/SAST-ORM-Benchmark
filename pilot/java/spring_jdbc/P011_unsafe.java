import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;
import java.util.List;
import java.util.Map;

class P011_unsafe {

    public List<Map<String, Object>> searchUser(
            HttpServletRequest request,
            JdbcTemplate jdbcTemplate) {

        String username = request.getParameter("username");

        String query = "SELECT * FROM users WHERE username = '"
                + username + "'";

        return jdbcTemplate.queryForList(query);
    }
}
