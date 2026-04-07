import { useEffect, useState } from "react";

const defaultForm = {
  title: "",
  description: "",
  priority: "medium",
  status: "todo",
  assignee_id: ""
};

function TaskForm({ users, onSubmit, initialValue, onCancel, submitLabel = "Save task" }) {
  const [form, setForm] = useState(defaultForm);

  useEffect(() => {
    if (initialValue) {
      setForm({
        title: initialValue.title,
        description: initialValue.description || "",
        priority: initialValue.priority,
        status: initialValue.status,
        assignee_id: initialValue.assignee_id || ""
      });
      return;
    }
    setForm(defaultForm);
  }, [initialValue]);

  const handleChange = (event) => {
    const { name, value } = event.target;
    setForm((current) => ({ ...current, [name]: value }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    await onSubmit({
      ...form,
      assignee_id: form.assignee_id ? Number(form.assignee_id) : null
    });
    if (!initialValue) {
      setForm(defaultForm);
    }
  };

  return (
    <form className="panel form-grid" onSubmit={handleSubmit}>
      <div className="panel-heading">
        <h3>{initialValue ? "Edit task" : "Create task"}</h3>
        {initialValue && (
          <button type="button" className="ghost-button" onClick={onCancel}>
            Cancel
          </button>
        )}
      </div>

      <label>
        Title
        <input name="title" value={form.title} onChange={handleChange} required minLength={3} />
      </label>

      <label>
        Description
        <textarea name="description" value={form.description} onChange={handleChange} rows="4" />
      </label>

      <label>
        Priority
        <select name="priority" value={form.priority} onChange={handleChange}>
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
        </select>
      </label>

      <label>
        Status
        <select name="status" value={form.status} onChange={handleChange}>
          <option value="todo">To Do</option>
          <option value="in_progress">In Progress</option>
          <option value="completed">Completed</option>
        </select>
      </label>

      <label>
        Assign to
        <select name="assignee_id" value={form.assignee_id} onChange={handleChange}>
          <option value="">Unassigned</option>
          {users.map((user) => (
            <option key={user.id} value={user.id}>
              {user.full_name}
            </option>
          ))}
        </select>
      </label>

      <button type="submit">{submitLabel}</button>
    </form>
  );
}

export default TaskForm;
