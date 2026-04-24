import React from 'react';

function TaskList({ tasks, onComplete, onIncomplete, onDelete, onEdit }) {
  if (tasks.length === 0) {
    return (
      <div className="empty-state">
        <div className="empty-state-icon">📝</div>
        <h3 className="empty-state-title">No tasks found</h3>
        <p className="empty-state-text">Create a new task to get started!</p>
      </div>
    );
  }

  return (
    <div className="tasks-list">
      {tasks.map(task => (
        <div
          key={task.id}
          className={`task-item ${task.completed ? 'completed' : ''}`}
        >
          <div className="task-header">
            <div style={{ display: 'flex', alignItems: 'flex-start', gap: '12px', flex: 1 }}>
              <input
                type="checkbox"
                className="task-checkbox"
                checked={task.completed}
                onChange={() =>
                  task.completed ? onIncomplete(task.id) : onComplete(task.id)
                }
              />
              <div style={{ flex: 1 }}>
                <h3 className="task-title">{task.title}</h3>
                <p className="task-description">{task.description}</p>
              </div>
            </div>
            <span className={`priority-badge priority-${task.priority.toLowerCase()}`}>
              {task.priority}
            </span>
          </div>

          <div className="task-meta">
            <span className="task-category">📁 {task.category}</span>
            {task.due_date && (
              <span className="task-date">📅 {new Date(task.due_date).toLocaleDateString()}</span>
            )}
            {task.completed_at && (
              <span style={{
                display: 'inline-block',
                padding: '4px 8px',
                background: '#dcfce7',
                borderRadius: '4px',
                fontSize: '12px',
                color: '#166534'
              }}>
                ✓ Completed
              </span>
            )}
          </div>

          <div className="task-actions">
            <button
              className="btn btn-secondary btn-small"
              onClick={() => onEdit(task)}
            >
              ✏️ Edit
            </button>
            <button
              className="btn btn-danger btn-small"
              onClick={() => onDelete(task.id)}
            >
              🗑️ Delete
            </button>
          </div>
        </div>
      ))}
    </div>
  );
}

export default TaskList;
