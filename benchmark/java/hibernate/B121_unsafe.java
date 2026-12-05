import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B121_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String email = request.getParameter("email");
        String sql = "SELECT * FROM users WHERE email = '" + email + "'";
        return session.createNativeQuery(sql).getResultList();
    }
}
