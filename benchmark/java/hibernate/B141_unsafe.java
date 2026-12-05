import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B141_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String id = request.getParameter("id");
        return session.createNativeQuery(
            "DELETE FROM orders WHERE id = " + id
        ).executeUpdate();
    }
}
