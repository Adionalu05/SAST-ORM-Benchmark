import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B132_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String sort = request.getParameter("sort");
        String column = java.util.List.of("name", "price", "id")
            .contains(sort) ? sort : "id";
        return session.createNativeQuery(
            "SELECT * FROM products ORDER BY " + column
        ).getResultList();
    }
}
