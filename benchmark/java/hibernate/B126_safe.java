import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B126_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String name = request.getParameter("name");
        return session.createNativeQuery(
            "SELECT * FROM products WHERE name = :name"
        ).setParameter("name", name).getResultList();
    }
}
