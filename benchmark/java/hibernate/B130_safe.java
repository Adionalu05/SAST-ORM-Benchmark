import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B130_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String keyword = request.getParameter("keyword");
        return session.createNativeQuery(
            "SELECT * FROM products WHERE name LIKE :keyword"
        ).setParameter(
            "keyword", "%" + keyword + "%"
        ).getResultList();
    }
}
