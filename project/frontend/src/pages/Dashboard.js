import { useState, useEffect, useCallback } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import { getTasks, createTask, updateTask, deleteTask } from "../api/tasks";
import { getAllUsers, getAllTasksAdmin, deleteTaskAdmin } from "../api/admin";
import TaskCard from "../components/TaskCard";
import Toast, { useToast } from "../components/Toast";

export default function Dashboard() {
  const { user, logout, isAdmin } = useAuth();
  const navigate = useNavigate();
  const { toasts, addToast } = useToast();
  const [tasks, setTasks] = useState([]);
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState("tasks");
  const [newTask, setNewTask] = useState({ title: "", description: "" });
  const [creating, setCreating] = useState(false);
  const [filter, setFilter] = useState("all");

  const fetchTasks = useCallback(async () => {
    try {
      const res = isAdmin ? await getAllTasksAdmin() : await getTasks();
      setTasks(res.data.data || []);
    } catch {
      addToast("Failed to load tasks", "error");
    }
  }, [isAdmin]);

  const fetchUsers = useCallback(async () => {
    if (!isAdmin) return;
    try {
      const res = await getAllUsers();
      setUsers(res.data.data || []);
    } catch {
      addToast("Failed to load users", "error");
    }
  }, [isAdmin]);

  useEffect(() => {
    const init = async () => {
      setLoading(true);
      await fetchTasks();
      if (isAdmin) await fetchUsers();
      setLoading(false);
    };
    init();
  }, [fetchTasks, fetchUsers, isAdmin]);

  const handleCreateTask = async (e) => {
    e.preventDefault();
    if (!newTask.title.trim()) return;
    setCreating(true);
    try {
      await createTask({ title: newTask.title.trim(), description: newTask.description.trim() });
      setNewTask({ title: "", description: "" });
      await fetchTasks();
      addToast("Task created successfully");
    } catch (err) {
      addToast(err.response?.data?.message || "Failed to create task", "error");
    } finally {
      setCreating(false);
    }
  };

  const handleUpdateTask = async (id, data) => {
    try {
      await updateTask(id, data);
      await fetchTasks();
      addToast("Task updated");
    } catch (err) {
      addToast(err.response?.data?.message || "Failed to update task", "error");
    }
  };

  const handleDeleteTask = async (id) => {
    try {
      if (isAdmin) await deleteTaskAdmin(id);
      else await deleteTask(id);
      await fetchTasks();
      addToast("Task deleted");
    } catch (err) {
      addToast(err.response?.data?.message || "Failed to delete task", "error");
    }
  };

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  const filteredTasks = tasks.filter((t) => {
    if (filter === "pending") return !t.completed;
    if (filter === "completed") return t.completed;
    return true;
  });

  const stats = {
    total: tasks.length,
    completed: tasks.filter((t) => t.completed).length,
    pending: tasks.filter((t) => !t.completed).length,
  };

  return (
    <div className="dashboard">
      <Toast toasts={toasts} />

      <header className="topbar">
        <div className="topbar__brand">
          <span className="logo-mark logo-mark--sm">TF</span>
          <span className="logo-text">TaskFlow</span>
        </div>
        <div className="topbar__right">
          <span className="topbar__user">
            <span className="topbar__avatar">{user?.username?.[0]?.toUpperCase()}</span>
            <span className="topbar__username">{user?.username}</span>
            {isAdmin && <span className="badge badge--admin">Admin</span>}
          </span>
          <button className="btn btn--ghost btn--sm" onClick={handleLogout}>
            Sign out
          </button>
        </div>
      </header>

      <main className="dashboard-main">
        <div className="dashboard-container">
          {isAdmin && (
            <nav className="tab-nav">
              <button
                className={`tab-nav__item ${activeTab === "tasks" ? "tab-nav__item--active" : ""}`}
                onClick={() => setActiveTab("tasks")}
              >
                All Tasks
              </button>
              <button
                className={`tab-nav__item ${activeTab === "users" ? "tab-nav__item--active" : ""}`}
                onClick={() => setActiveTab("users")}
              >
                Users
              </button>
            </nav>
          )}

          {(activeTab === "tasks" || !isAdmin) && (
            <>
              <div className="stats-row">
                <div className="stat-card">
                  <span className="stat-card__num">{stats.total}</span>
                  <span className="stat-card__label">Total</span>
                </div>
                <div className="stat-card stat-card--pending">
                  <span className="stat-card__num">{stats.pending}</span>
                  <span className="stat-card__label">In Progress</span>
                </div>
                <div className="stat-card stat-card--done">
                  <span className="stat-card__num">{stats.completed}</span>
                  <span className="stat-card__label">Completed</span>
                </div>
              </div>

              {!isAdmin && (
                <div className="create-panel">
                  <h2 className="section-title">New Task</h2>
                  <form onSubmit={handleCreateTask} className="create-form">
                    <input
                      className="input"
                      placeholder="Task title *"
                      value={newTask.title}
                      onChange={(e) => setNewTask({ ...newTask, title: e.target.value })}
                      required
                    />
                    <textarea
                      className="input input--textarea"
                      placeholder="Description (optional)"
                      rows={3}
                      value={newTask.description}
                      onChange={(e) => setNewTask({ ...newTask, description: e.target.value })}
                    />
                    <button type="submit" className="btn btn--primary" disabled={creating}>
                      {creating ? <span className="spinner" /> : "+ Add Task"}
                    </button>
                  </form>
                </div>
              )}

              <div className="tasks-section">
                <div className="tasks-header">
                  <h2 className="section-title">{isAdmin ? "All Tasks" : "My Tasks"}</h2>
                  <div className="filter-tabs">
                    {["all", "pending", "completed"].map((f) => (
                      <button
                        key={f}
                        className={`filter-tab ${filter === f ? "filter-tab--active" : ""}`}
                        onClick={() => setFilter(f)}
                      >
                        {f.charAt(0).toUpperCase() + f.slice(1)}
                      </button>
                    ))}
                  </div>
                </div>

                {loading ? (
                  <div className="loading-state">
                    <div className="loader" />
                    <p>Loading tasks...</p>
                  </div>
                ) : filteredTasks.length === 0 ? (
                  <div className="empty-state">
                    <div className="empty-state__icon">◫</div>
                    <p className="empty-state__text">
                      {filter === "all" ? "No tasks yet. Create your first one!" : `No ${filter} tasks.`}
                    </p>
                  </div>
                ) : (
                  <div className="task-grid">
                    {filteredTasks.map((task) => (
                      <TaskCard
                        key={task.id}
                        task={task}
                        onUpdate={handleUpdateTask}
                        onDelete={handleDeleteTask}
                        isAdmin={isAdmin}
                      />
                    ))}
                  </div>
                )}
              </div>
            </>
          )}

          {isAdmin && activeTab === "users" && (
            <div className="users-section">
              <h2 className="section-title">Registered Users ({users.length})</h2>
              {users.length === 0 ? (
                <div className="empty-state">
                  <p>No users found.</p>
                </div>
              ) : (
                <div className="users-table-wrap">
                  <table className="users-table">
                    <thead>
                      <tr>
                        <th>ID</th>
                        <th>Username</th>
                        <th>Email</th>
                        <th>Role</th>
                        <th>Joined</th>
                      </tr>
                    </thead>
                    <tbody>
                      {users.map((u) => (
                        <tr key={u.id}>
                          <td>{u.id}</td>
                          <td><strong>{u.username}</strong></td>
                          <td>{u.email}</td>
                          <td>
                            <span className={`badge ${u.role === "admin" ? "badge--admin" : "badge--user"}`}>
                              {u.role}
                            </span>
                          </td>
                          <td>{new Date(u.created_at).toLocaleDateString()}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          )}
        </div>
      </main>
    </div>
  );
}
