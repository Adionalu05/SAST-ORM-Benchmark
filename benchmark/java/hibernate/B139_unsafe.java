import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B139_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String status = request.getParameter("status");
        return session.createNativeQuery(
            "UPDATE orders SET status = '" + status + "' WHERE id = 1"
        ).executeUpdate();
    }
}
