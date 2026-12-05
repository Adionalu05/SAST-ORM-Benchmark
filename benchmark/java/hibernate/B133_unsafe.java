import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B133_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String field = request.getParameter("field");
        return session.createNativeQuery(
            "SELECT " + field + " FROM customers"
        ).getResultList();
    }
}
