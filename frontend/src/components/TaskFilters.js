import React from 'react';

function TaskFilters({ filters, setFilters }) {
  const handleSearchChange = (e) => {
    setFilters(prev => ({
      ...prev,
      search: e.target.value
    }));
  };

  const handleCategoryChange = (e) => {
    setFilters(prev => ({
      ...prev,
      category: e.target.value
    }));
  };

  const handlePriorityChange = (priority) => {
    setFilters(prev => ({
      ...prev,
      priority: prev.priority === priority ? '' : priority
    }));
  };

  const handleCompletedChange = (e) => {
    setFilters(prev => ({
      ...prev,
      showCompleted: e.target.checked
    }));
  };

  const handleReset = () => {
    setFilters({
      category: '',
      priority: '',
      search: '',
      showCompleted: true
    });
  };

  return (
    <div className="filters-container">
      <div className="form-group">
        <label className="form-label" style={{ marginBottom: '8px' }}>Search</label>
        <input
          type="text"
          className="form-input"
          placeholder="Search tasks..."
          value={filters.search}
          onChange={handleSearchChange}
          style={{ fontSize: '13px' }}
        />
      </div>

      <div className="form-group">
        <label className="form-label" style={{ marginBottom: '8px' }}>Priority</label>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '6px' }}>
          {['HIGH', 'MEDIUM', 'LOW'].map(priority => (
            <label key={priority} style={{ display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer', fontSize: '13px' }}>
              <input
                type="checkbox"
                checked={filters.priority === priority}
                onChange={() => handlePriorityChange(priority)}
                style={{ cursor: 'pointer' }}
              />
              <span className={`priority-badge priority-${priority.toLowerCase()}`} style={{ padding: '2px 6px', fontSize: '11px' }}>
                {priority}
              </span>
            </label>
          ))}
        </div>
      </div>

      <div className="form-group">
        <label style={{ display: 'flex', alignItems: 'center', gap: '8px', cursor: 'pointer', fontSize: '13px' }}>
          <input
            type="checkbox"
            checked={filters.showCompleted}
            onChange={handleCompletedChange}
            style={{ cursor: 'pointer' }}
          />
          Show completed tasks
        </label>
      </div>

      {(filters.search || filters.priority || filters.category) && (
        <button
          className="btn btn-secondary"
          style={{ width: '100%', fontSize: '13px', padding: '8px 12px' }}
          onClick={handleReset}
        >
          Reset Filters
        </button>
      )}
    </div>
  );
}

export default TaskFilters;
