import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B147_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String email = request.getParameter("email");

        java.util.function.Function<String, String> builder =
            value -> "SELECT * FROM users WHERE email = '" + value + "'";

        String sql = builder.apply(email);

        return session.createNativeQuery(sql).getResultList();
    }
}
