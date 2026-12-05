import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B125_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String name = request.getParameter("name");
        String sql = String.format(
            "SELECT * FROM products WHERE name = '%s'", name
        );
        return session.createNativeQuery(sql).getResultList();
    }
}
