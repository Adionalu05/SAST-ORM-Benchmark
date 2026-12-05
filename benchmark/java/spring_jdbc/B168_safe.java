import org.springframework.jdbc.core.JdbcTemplate;
import jakarta.servlet.http.HttpServletRequest;

class B168_safe {

    public Object runQuery(
        HttpServletRequest request, JdbcTemplate jdbc) {
String ids = request.getParameter("ids");

        Object[] values = java.util.Arrays.stream(ids.split(","))
            .map(Long::parseLong)
            .toArray();

        String placeholders = String.join(
            ",", java.util.Collections.nCopies(values.length, "?")
        );

        return jdbc.queryForList(
            "SELECT * FROM products WHERE id IN (" +
            placeholders + ")", values
        );
    }
}
