import { describe, expect, test, vi } from "vitest";
import { render, screen } from "@testing-library/react";
import { MemoryRouter, Routes, Route } from "react-router-dom";
import ProtectedRoute from "../components/ProtectedRoute";
import { useAuth } from "../context/AuthContext";

vi.mock("../context/AuthContext", () => ({
  useAuth: vi.fn()
}));

describe("ProtectedRoute", () => {
  test("shows loading while we wait on auth stuff", () => {
    useAuth.mockReturnValue({ user: null, loading: true });

    render(<ProtectedRoute><div>Secret content</div></ProtectedRoute>);

    expect(screen.getByText("Loading...")).toBeInTheDocument();
  });

  test("lets the logged in person see the page", () => {
    useAuth.mockReturnValue({ user: { id: 1, full_name: "Alice QA" }, loading: false });

    render(<ProtectedRoute><div>Secret content</div></ProtectedRoute>);

    expect(screen.getByText("Secret content")).toBeInTheDocument();
  });

  test("kicks you to login if you are not signed in", () => {
    useAuth.mockReturnValue({ user: null, loading: false });

    render(
      <MemoryRouter initialEntries={["/dashboard"]}>
        <Routes>
          <Route
            path="/dashboard"
            element={
              <ProtectedRoute>
                <div>Secret content</div>
              </ProtectedRoute>
            }
          />
          <Route path="/login" element={<div>Login page</div>} />
        </Routes>
      </MemoryRouter>
    );

    // if auth is missing, we should end up here instead
    expect(screen.getByText("Login page")).toBeInTheDocument();
  });
});
