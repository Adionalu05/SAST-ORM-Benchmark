import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B175_unsafe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String category = request.getParameter("category");
        String sql = "SELECT * FROM products";

        if (category != null) {
            sql += " WHERE category = '" + category + "'";
        }

        return jdbc.queryForList(sql);
    }
}
