import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B159_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String keyword = request.getParameter("keyword");
        String sql = "SELECT * FROM products WHERE name LIKE '%"
            + keyword + "%'";
        return jdbc.queryForList(sql);
    }
}
