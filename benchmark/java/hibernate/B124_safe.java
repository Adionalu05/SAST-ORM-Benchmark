import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B124_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String city = request.getParameter("city");
        return session.createNativeQuery(
            "SELECT * FROM customers WHERE city = :city"
        ).setParameter("city", city).getResultList();
    }
}
