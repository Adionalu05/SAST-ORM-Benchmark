import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B140_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String status = request.getParameter("status");
        return session.createNativeQuery(
            "UPDATE orders SET status = :status WHERE id = 1"
        ).setParameter("status", status).executeUpdate();
    }
}
