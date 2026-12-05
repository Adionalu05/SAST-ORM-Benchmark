import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B142_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String id = request.getParameter("id");
        return session.createNativeQuery(
            "DELETE FROM orders WHERE id = :id"
        ).setParameter("id", Long.parseLong(id)).executeUpdate();
    }
}
