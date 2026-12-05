import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B137_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String ids = request.getParameter("ids");
        return session.createNativeQuery(
            "SELECT * FROM products WHERE id IN (" + ids + ")"
        ).getResultList();
    }
}
