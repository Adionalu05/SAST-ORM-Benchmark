import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B127_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String id = request.getParameter("id");
        return session.createNativeQuery(
            "SELECT * FROM orders WHERE id = " + id
        ).getResultList();
    }
}
