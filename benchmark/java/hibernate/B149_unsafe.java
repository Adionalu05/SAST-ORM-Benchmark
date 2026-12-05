import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B149_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String id = request.getParameter("id");

        if (id == null || id.isEmpty()) {
            throw new IllegalArgumentException("Invalid input");
        }

        return session.createNativeQuery(
            "SELECT * FROM orders WHERE id = " + id
        ).getResultList();
    }
}
