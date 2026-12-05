import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B150_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String id = request.getParameter("id");

        if (id == null || !id.matches("[0-9]{1,9}")) {
            throw new IllegalArgumentException("Invalid input");
        }

        return session.createNativeQuery(
            "SELECT * FROM orders WHERE id = " + Long.parseLong(id)
        ).getResultList();
    }
}
