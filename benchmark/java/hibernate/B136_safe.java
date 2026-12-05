import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B136_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String table = request.getParameter("table");
        String selected = java.util.List.of("products", "orders")
            .contains(table) ? table : "products";
        return session.createNativeQuery(
            "SELECT * FROM " + selected
        ).getResultList();
    }
}
