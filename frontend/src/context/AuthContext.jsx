import { createContext, useContext, useEffect, useState } from "react";
import { api } from "../api/client";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const storedUser = localStorage.getItem("task_app_user");
    if (storedUser) {
      setUser(JSON.parse(storedUser));
    }
    setLoading(false);
  }, []);

  const login = async (credentials) => {
    const tokenResponse = await api.login(credentials);
    localStorage.setItem("task_app_token", tokenResponse.access_token);
    const users = await api.listUsers();
    const matchedUser = users.find((item) => item.email === credentials.email);
    localStorage.setItem("task_app_user", JSON.stringify(matchedUser));
    setUser(matchedUser);
  };

  const register = async (payload) => {
    await api.register(payload);
    await login({ email: payload.email, password: payload.password });
  };

  const logout = () => {
    localStorage.removeItem("task_app_token");
    localStorage.removeItem("task_app_user");
    setUser(null);
  };

  const refreshProfile = async () => {
    const storedUser = localStorage.getItem("task_app_user");
    if (!storedUser) {
      return;
    }
    const current = JSON.parse(storedUser);
    const next = await api.getUser(current.id);
    localStorage.setItem("task_app_user", JSON.stringify(next));
    setUser(next);
  };

  return (
    <AuthContext.Provider value={{ user, loading, login, register, logout, refreshProfile }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
