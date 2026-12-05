import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B123_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String city = request.getParameter("city");
        String sql = "SELECT * FROM customers WHERE city = '%s'"
            .formatted(city);
        return session.createNativeQuery(sql).getResultList();
    }
}
