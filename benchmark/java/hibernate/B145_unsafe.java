import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B145_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String category = request.getParameter("category");
        String sql = "SELECT * FROM products";

        if (category != null) {
            sql += " WHERE category = '" + category + "'";
        }

        return session.createNativeQuery(sql).getResultList();
    }
}
