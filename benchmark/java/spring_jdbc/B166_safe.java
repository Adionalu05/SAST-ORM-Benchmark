import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B166_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String table = request.getParameter("table");
        String selected = java.util.List.of("products", "orders")
            .contains(table) ? table : "products";

        return jdbc.queryForList(
            "SELECT * FROM " + selected
        );
    }
}
