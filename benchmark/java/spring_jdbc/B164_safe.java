import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B164_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String field = request.getParameter("field");
        String column = java.util.List.of("id", "name", "email")
            .contains(field) ? field : "id";

        return jdbc.queryForList(
            "SELECT " + column + " FROM customers"
        );
    }
}
