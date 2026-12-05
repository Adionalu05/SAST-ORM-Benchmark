import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B131_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String sort = request.getParameter("sort");
        return session.createNativeQuery(
            "SELECT * FROM products ORDER BY " + sort
        ).getResultList();
    }
}
