import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B129_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String keyword = request.getParameter("keyword");
        String sql = "SELECT * FROM products WHERE name LIKE '%"
            + keyword + "%'";
        return session.createNativeQuery(sql).getResultList();
    }
}
