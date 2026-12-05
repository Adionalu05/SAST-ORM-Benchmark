import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;

class B143_unsafe {

    public Object runQuery(
        HttpServletRequest request, Session session) {
String email = request.getParameter("email");
        return session.createQuery(
            "FROM User WHERE email = '" + email + "'"
        ).getResultList();
    }
}
