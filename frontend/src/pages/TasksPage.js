import React, { useState, useEffect } from 'react';
import TaskList from '../components/TaskList';
import TaskForm from '../components/TaskForm';
import TaskFilters from '../components/TaskFilters';
import '../styles/TasksPage.css';

function TasksPage({ user, token, onLogout }) {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [showForm, setShowForm] = useState(false);
  const [filters, setFilters] = useState({
    category: '',
    priority: '',
    search: '',
    showCompleted: true
  });
  const [editingTask, setEditingTask] = useState(null);

  // Fetch tasks
  const fetchTasks = async () => {
    try {
      setLoading(true);
      const params = new URLSearchParams();
      if (filters.category) params.append('category', filters.category);
      if (filters.priority) params.append('priority', filters.priority);
      if (filters.search) params.append('search', filters.search);
      params.append('completed', filters.showCompleted);

      const response = await fetch(`http://localhost:5000/api/tasks?${params}`, {
        headers: { 'Authorization': `Bearer ${token}` }
      });

      if (!response.ok) throw new Error('Failed to fetch tasks');
      const data = await response.json();
      setTasks(data.tasks);
    } catch (err) {
      setError('Error loading tasks');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTasks();
  }, [filters]);

  const handleAddTask = async (taskData) => {
    try {
      setError('');
      const endpoint = editingTask
        ? `http://localhost:5000/api/tasks/${editingTask.id}`
        : 'http://localhost:5000/api/tasks';

      const response = await fetch(endpoint, {
        method: editingTask ? 'PUT' : 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify(taskData)
      });

      if (!response.ok) {
        const data = await response.json();
        throw new Error(data.error || 'Failed to save task');
      }

      setSuccess(editingTask ? 'Task updated successfully!' : 'Task created successfully!');
      setTimeout(() => setSuccess(''), 3000);
      setShowForm(false);
      setEditingTask(null);
      fetchTasks();
    } catch (err) {
      setError(err.message || 'Error saving task');
    }
  };

  const handleCompleteTask = async (taskId) => {
    try {
      const response = await fetch(`http://localhost:5000/api/tasks/${taskId}/complete`, {
        method: 'PUT',
        headers: { 'Authorization': `Bearer ${token}` }
      });

      if (!response.ok) throw new Error('Failed to update task');
      fetchTasks();
    } catch (err) {
      setError('Error updating task');
    }
  };

  const handleIncompleteTask = async (taskId) => {
    try {
      const response = await fetch(`http://localhost:5000/api/tasks/${taskId}/incomplete`, {
        method: 'PUT',
        headers: { 'Authorization': `Bearer ${token}` }
      });

      if (!response.ok) throw new Error('Failed to update task');
      fetchTasks();
    } catch (err) {
      setError('Error updating task');
    }
  };

  const handleDeleteTask = async (taskId) => {
    if (!window.confirm('Are you sure you want to delete this task?')) return;

    try {
      const response = await fetch(`http://localhost:5000/api/tasks/${taskId}`, {
        method: 'DELETE',
        headers: { 'Authorization': `Bearer ${token}` }
      });

      if (!response.ok) throw new Error('Failed to delete task');
      setSuccess('Task deleted successfully!');
      setTimeout(() => setSuccess(''), 3000);
      fetchTasks();
    } catch (err) {
      setError('Error deleting task');
    }
  };

  const handleEditTask = (task) => {
    setEditingTask(task);
    setShowForm(true);
  };

  const handleCloseForm = () => {
    setShowForm(false);
    setEditingTask(null);
  };

  return (
    <div className="tasks-page">
      {/* Header */}
      <header className="header">
        <div className="header-content">
          <h1 className="header-title">📋 Task Manager</h1>
          <div className="header-user">
            <div className="user-info">
              <div className="user-name">{user?.username}</div>
              <div className="user-email">{user?.email}</div>
            </div>
            <button className="btn btn-secondary btn-small" onClick={onLogout}>
              Logout
            </button>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="container">
        {error && <div className="message message-error">✗ {error}</div>}
        {success && <div className="message message-success">✓ {success}</div>}

        <div className="tasks-layout">
          {/* Sidebar with Filters */}
          <aside className="sidebar">
            <div className="card">
              <button
                className="btn btn-primary btn-block"
                onClick={() => setShowForm(true)}
              >
                + New Task
              </button>

              <div className="sidebar-section" style={{ marginTop: '24px' }}>
                <h3 className="sidebar-title">Filters</h3>
                <TaskFilters
                  filters={filters}
                  setFilters={setFilters}
                />
              </div>

              <div className="sidebar-section">
                <h3 className="sidebar-title">Statistics</h3>
                <div className="stats-box">
                  <div className="stat-item">
                    <div className="stat-value">{tasks.length}</div>
                    <div className="stat-label">Total Tasks</div>
                  </div>
                  <div className="stat-item">
                    <div className="stat-value" style={{ color: '#10b981' }}>
                      {tasks.filter(t => t.completed).length}
                    </div>
                    <div className="stat-label">Completed</div>
                  </div>
                  <div className="stat-item">
                    <div className="stat-value" style={{ color: '#f59e0b' }}>
                      {tasks.filter(t => !t.completed).length}
                    </div>
                    <div className="stat-label">Pending</div>
                  </div>
                </div>
              </div>
            </div>
          </aside>

          {/* Main Content Area */}
          <main className="tasks-main">
            {/* Add/Edit Task Form Modal */}
            {showForm && (
              <TaskForm
                token={token}
                task={editingTask}
                onSubmit={handleAddTask}
                onClose={handleCloseForm}
              />
            )}

            {/* Tasks List */}
            {loading ? (
              <div style={{ textAlign: 'center', padding: '48px 16px' }}>
                <div className="loading"></div>
                <p style={{ marginTop: '16px', color: '#9ca3af' }}>Loading tasks...</p>
              </div>
            ) : (
              <TaskList
                tasks={tasks}
                onComplete={handleCompleteTask}
                onIncomplete={handleIncompleteTask}
                onDelete={handleDeleteTask}
                onEdit={handleEditTask}
              />
            )}
          </main>
        </div>
      </div>
    </div>
  );
}

export default TasksPage;
