import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B135_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String table = request.getParameter("table");
        return session.createNativeQuery(
            "SELECT * FROM " + table
        ).getResultList();
    }
}
