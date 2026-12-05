import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B122_safe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String email = request.getParameter("email");
        return session.createNativeQuery(
            "SELECT * FROM users WHERE email = :email"
        ).setParameter("email", email).getResultList();
    }
}
