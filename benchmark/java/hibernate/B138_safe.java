import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B138_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String ids = request.getParameter("ids");

        java.util.List<Long> values =
            java.util.Arrays.stream(ids.split(","))
                .map(Long::parseLong)
                .toList();

        return session.createNativeQuery(
            "SELECT * FROM products WHERE id IN (:ids)"
        ).setParameterList("ids", values).getResultList();
    }
}
