import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B148_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String email = request.getParameter("email");

        java.util.function.Supplier<String> builder =
            () -> "SELECT * FROM users WHERE email = :email";

        String sql = builder.get();

        return session.createNativeQuery(sql)
            .setParameter("email", email).getResultList();
    }
}
