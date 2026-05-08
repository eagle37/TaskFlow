import { useState } from "react";

export default function TaskCard({ task, onUpdate, onDelete, isAdmin }) {
  const [editing, setEditing] = useState(false);
  const [title, setTitle] = useState(task.title);
  const [description, setDescription] = useState(task.description || "");
  const [loading, setLoading] = useState(false);

  const handleSave = async () => {
    if (!title.trim()) return;
    setLoading(true);
    await onUpdate(task.id, { title: title.trim(), description: description.trim() });
    setLoading(false);
    setEditing(false);
  };

  const handleToggle = () => onUpdate(task.id, { completed: !task.completed });
  const handleDelete = () => onDelete(task.id);

  const formattedDate = new Date(task.created_at).toLocaleDateString("en-US", {
    month: "short",
    day: "numeric",
    year: "numeric",
  });

  return (
    <div className={`task-card ${task.completed ? "task-card--done" : ""}`}>
      <div className="task-card__header">
        <button
          className={`task-check ${task.completed ? "task-check--done" : ""}`}
          onClick={handleToggle}
          title={task.completed ? "Mark incomplete" : "Mark complete"}
        >
          {task.completed ? "✓" : ""}
        </button>
        <div className="task-card__meta">
          <span className={`task-status ${task.completed ? "task-status--done" : "task-status--pending"}`}>
            {task.completed ? "Completed" : "In Progress"}
          </span>
          {isAdmin && task.username && (
            <span className="task-owner">@{task.username}</span>
          )}
        </div>
        <div className="task-card__actions">
          {!editing && (
            <button className="btn-icon btn-icon--edit" onClick={() => setEditing(true)} title="Edit">
              ✎
            </button>
          )}
          <button className="btn-icon btn-icon--delete" onClick={handleDelete} title="Delete">
            ✕
          </button>
        </div>
      </div>

      {editing ? (
        <div className="task-card__edit">
          <input
            className="input input--sm"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            placeholder="Task title"
          />
          <textarea
            className="input input--sm input--textarea"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="Description (optional)"
            rows={3}
          />
          <div className="task-card__edit-actions">
            <button className="btn btn--primary btn--sm" onClick={handleSave} disabled={loading}>
              {loading ? "Saving..." : "Save"}
            </button>
            <button className="btn btn--ghost btn--sm" onClick={() => setEditing(false)}>
              Cancel
            </button>
          </div>
        </div>
      ) : (
        <div className="task-card__body">
          <h3 className="task-card__title">{task.title}</h3>
          {task.description && <p className="task-card__desc">{task.description}</p>}
          <span className="task-card__date">{formattedDate}</span>
        </div>
      )}
    </div>
  );
}
