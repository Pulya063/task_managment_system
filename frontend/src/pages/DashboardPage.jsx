import { useEffect, useState } from "react";
import { api } from "../api/client";
import StatCard from "../components/StatCard";
import TaskForm from "../components/TaskForm";
import TaskTable from "../components/TaskTable";
import { useAuth } from "../context/AuthContext";

function DashboardPage() {
  const { user } = useAuth();
  const [users, setUsers] = useState([]);
  const [tasks, setTasks] = useState([]);
  const [stats, setStats] = useState(null);
  const [editingTask, setEditingTask] = useState(null);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const loadData = async () => {
    const [usersResponse, tasksResponse, statsResponse] = await Promise.all([
      api.listUsers(),
      api.getTasks(),
      api.getDashboardStats()
    ]);
    setUsers(usersResponse);
    setTasks(tasksResponse);
    setStats(statsResponse);
  };

  useEffect(() => {
    loadData().catch((err) => setError(err.message));
  }, []);

  const handleCreate = async (payload) => {
    try {
      setError("");
      setMessage("");
      await api.createTask(payload);
      setMessage("Task created successfully.");
      await loadData();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleUpdate = async (payload) => {
    try {
      setError("");
      setMessage("");
      await api.updateTask(editingTask.id, payload);
      setEditingTask(null);
      setMessage("Task updated successfully.");
      await loadData();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleDelete = async (taskId) => {
    try {
      setError("");
      setMessage("");
      await api.deleteTask(taskId);
      setMessage("Task deleted successfully.");
      await loadData();
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="page-shell">
      <section className="hero-panel">
        <div>
          <p className="eyebrow">Welcome back</p>
          <h2>{user?.full_name}</h2>
          <p>
            Track assigned work, validate status changes, and exercise the same flows covered in the QA
            documentation bundle.
          </p>
        </div>
        <div className="hero-meta">
          <span>{user?.job_title || "QA Engineer"}</span>
          <span>{tasks.length} visible tasks</span>
        </div>
      </section>

      {message && <div className="notice success">{message}</div>}
      {error && <div className="notice error">{error}</div>}

      {stats && (
        <section className="stats-grid">
          <StatCard title="Total tasks" value={stats.total_tasks} helper="Owner or assignee" />
          <StatCard title="Completed" value={stats.completed_tasks} helper="Ready for regression" />
          <StatCard title="In progress" value={stats.in_progress_tasks} helper="Active execution" />
          <StatCard title="High priority" value={stats.high_priority_tasks} helper="Critical focus items" />
        </section>
      )}

      <section className="content-grid">
        <TaskForm
          users={users}
          initialValue={editingTask}
          onSubmit={editingTask ? handleUpdate : handleCreate}
          onCancel={() => setEditingTask(null)}
          submitLabel={editingTask ? "Update task" : "Create task"}
        />
        <div className="panel qa-panel">
          <div className="panel-heading">
            <h3>QA focus areas</h3>
          </div>
          <ul className="qa-list">
            <li>Manual test coverage for authentication, CRUD, assignment, and dashboard metrics</li>
            <li>Postman-ready API contract with positive and negative scenarios</li>
            <li>SQL validation queries for backend-to-database consistency checks</li>
            <li>Agile-ready artifacts including bug tickets, sprint board, and exit criteria</li>
          </ul>
        </div>
      </section>

      <TaskTable tasks={tasks} onEdit={setEditingTask} onDelete={handleDelete} />
    </div>
  );
}

export default DashboardPage;
