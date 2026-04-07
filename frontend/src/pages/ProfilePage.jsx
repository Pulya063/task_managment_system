import { useState } from "react";
import { api } from "../api/client";
import { useAuth } from "../context/AuthContext";

function ProfilePage() {
  const { user, refreshProfile } = useAuth();
  const [form, setForm] = useState({
    full_name: user?.full_name || "",
    email: user?.email || "",
    job_title: user?.job_title || "",
    bio: user?.bio || "",
    password: ""
  });
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (event) => {
    event.preventDefault();
    try {
      const payload = { ...form };
      if (!payload.password) {
        delete payload.password;
      }
      await api.updateUser(user.id, payload);
      await refreshProfile();
      setMessage("Profile updated successfully.");
      setError("");
      setForm((current) => ({ ...current, password: "" }));
    } catch (err) {
      setError(err.message);
      setMessage("");
    }
  };

  return (
    <div className="page-shell">
      <section className="hero-panel">
        <div>
          <p className="eyebrow">Profile management</p>
          <h2>Edit account</h2>
          <p>Validate profile updates, email uniqueness, and protected endpoint behavior.</p>
        </div>
      </section>

      {message && <div className="notice success">{message}</div>}
      {error && <div className="notice error">{error}</div>}

      <form className="panel form-grid profile-form" onSubmit={handleSubmit}>
        <label>
          Full name
          <input
            value={form.full_name}
            onChange={(event) => setForm((current) => ({ ...current, full_name: event.target.value }))}
            required
          />
        </label>
        <label>
          Email
          <input
            type="email"
            value={form.email}
            onChange={(event) => setForm((current) => ({ ...current, email: event.target.value }))}
            required
          />
        </label>
        <label>
          Job title
          <input
            value={form.job_title}
            onChange={(event) => setForm((current) => ({ ...current, job_title: event.target.value }))}
          />
        </label>
        <label>
          New password
          <input
            type="password"
            value={form.password}
            onChange={(event) => setForm((current) => ({ ...current, password: event.target.value }))}
            minLength={8}
            placeholder="Leave blank to keep current password"
          />
        </label>
        <label>
          Bio
          <textarea
            rows="5"
            value={form.bio}
            onChange={(event) => setForm((current) => ({ ...current, bio: event.target.value }))}
          />
        </label>
        <button type="submit">Save profile</button>
      </form>
    </div>
  );
}

export default ProfilePage;
