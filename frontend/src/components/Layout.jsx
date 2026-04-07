import { Link, useLocation, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function Layout({ children }) {
  const { user, logout } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div>
          <p className="eyebrow">QA Portfolio Project</p>
          <h1>Task Management System</h1>
          <p className="sidebar-copy">
            Manual testing, API validation, SQL checks, and workflow tracking in one place.
          </p>
        </div>

        <nav className="nav-links">
          <Link className={location.pathname === "/dashboard" ? "active" : ""} to="/dashboard">
            Dashboard
          </Link>
          <Link className={location.pathname === "/profile" ? "active" : ""} to="/profile">
            Profile
          </Link>
        </nav>

        <div className="profile-chip">
          <strong>{user?.full_name}</strong>
          <span>{user?.job_title || "QA Engineer"}</span>
          <button type="button" onClick={handleLogout}>
            Logout
          </button>
        </div>
      </aside>

      <main className="main-content">{children}</main>
    </div>
  );
}

export default Layout;
