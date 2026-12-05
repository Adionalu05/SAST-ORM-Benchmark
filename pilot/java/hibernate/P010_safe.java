import org.hibernate.Session;
import jakarta.servlet.http.HttpServletRequest;
import java.util.List;

class P010_safe {

    public List<?> searchUser(
            HttpServletRequest request, Session session) {

        String username = request.getParameter("username");

        String query = "SELECT * FROM users WHERE username = :username";

        return session.createNativeQuery(query)
                .setParameter("username", username)
                .getResultList();
    }
}
