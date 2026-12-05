import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B134_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String field = request.getParameter("field");
        String column = java.util.List.of("id", "name", "email")
            .contains(field) ? field : "id";
        return session.createNativeQuery(
            "SELECT " + column + " FROM customers"
        ).getResultList();
    }
}
