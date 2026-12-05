import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B146_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String category = request.getParameter("category");

        if (category != null) {
            return session.createNativeQuery(
                "SELECT * FROM products WHERE category = :category"
            ).setParameter("category", category).getResultList();
        }

        return session.createNativeQuery(
            "SELECT * FROM products"
        ).getResultList();
    }
}
