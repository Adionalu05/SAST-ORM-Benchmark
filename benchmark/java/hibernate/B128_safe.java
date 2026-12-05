import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B128_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String id = request.getParameter("id");
        return session.createNativeQuery(
            "SELECT * FROM orders WHERE id = :id"
        ).setParameter("id", Long.parseLong(id)).getResultList();
    }
}
