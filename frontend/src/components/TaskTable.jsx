function TaskTable({ tasks, onEdit, onDelete }) {
  if (tasks.length === 0) {
    return (
      <div className="panel">
        <h3>No tasks yet</h3>
        <p>Create one from the form to start exploring the QA scenarios.</p>
      </div>
    );
  }

  return (
    <div className="panel">
      <div className="panel-heading">
        <h3>Task list</h3>
        <span>{tasks.length} records</span>
      </div>

      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Title</th>
              <th>Priority</th>
              <th>Status</th>
              <th>Assignee</th>
              <th>Owner</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {tasks.map((task) => (
              <tr key={task.id}>
                <td>
                  <strong>{task.title}</strong>
                  <p>{task.description || "No description"}</p>
                </td>
                <td>
                  <span className={`badge ${task.priority}`}>{task.priority}</span>
                </td>
                <td>
                  <span className={`badge status-${task.status}`}>{task.status.replace("_", " ")}</span>
                </td>
                <td>{task.assignee?.full_name || "Unassigned"}</td>
                <td>{task.owner?.full_name}</td>
                <td className="actions">
                  <button type="button" className="ghost-button" onClick={() => onEdit(task)}>
                    Edit
                  </button>
                  <button type="button" className="danger-button" onClick={() => onDelete(task.id)}>
                    Delete
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default TaskTable;
