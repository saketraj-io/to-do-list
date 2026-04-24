# Task Manager - Professional Full-Stack Application

A modern, full-stack task management application built with **React** frontend and **Flask** backend. Features user authentication, task priorities, categories, due dates, and advanced filtering.

## 📋 Features

✅ **User Authentication** - Secure login and registration with JWT tokens  
✅ **Task Management** - Create, read, update, and delete tasks  
✅ **Priority Levels** - Set tasks as High, Medium, or Low priority  
✅ **Categories** - Organize tasks by categories  
✅ **Due Dates** - Set and track task deadlines  
✅ **Advanced Filtering** - Search, filter by priority/category, toggle completed tasks  
✅ **Task Status** - Mark tasks as complete/incomplete  
✅ **Statistics** - View task completion statistics  
✅ **Responsive Design** - Works on desktop and mobile devices  
✅ **Colored UI** - Modern, intuitive interface with color-coded priorities

## 🏗️ Project Structure

```
todo-list-python-master/
├── backend/
│   ├── app.py                 # Flask application entry point
│   ├── requirements.txt       # Python dependencies
│   ├── users_data.json       # User data storage (auto-created)
│   └── tasks_data.json       # Task data storage (auto-created)
└── frontend/
    ├── public/
    │   └── index.html         # HTML entry point
    ├── src/
    │   ├── App.js             # Main React component
    │   ├── App.css            # Global styles
    │   ├── index.js           # React DOM render
    │   ├── pages/
    │   │   ├── AuthPage.js    # Login/Register page
    │   │   └── TasksPage.js   # Main tasks page
    │   ├── components/
    │   │   ├── TaskList.js    # Task list display
    │   │   ├── TaskForm.js    # Task form modal
    │   │   └── TaskFilters.js # Filter controls
    │   └── styles/
    │       ├── AuthPage.css   # Auth page styles
    │       └── TasksPage.css  # Tasks page styles
    └── package.json           # Node dependencies
```

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+** (for backend)
- **Node.js 14+** (for frontend)
- **npm** or **yarn** (Node package manager)

### 1. Backend Setup

Navigate to the backend directory:

```bash
cd todo-list-python-master
```

Create a Python virtual environment:

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

### 2. Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install Node dependencies:

```bash
npm install
```

### 3. Running the Application

**Terminal 1 - Start the Backend (Flask API):**

```bash
cd todo-list-python-master
# Make sure your virtual environment is activated
python app.py
```

The backend will run on: `http://localhost:5000`

**Terminal 2 - Start the Frontend (React):**

```bash
cd frontend
npm start
```

The frontend will open in your browser at: `http://localhost:3000`

## 📖 Usage Guide

### 1. Authentication

- **Register**: Create a new account with username, email, and password
- **Login**: Sign in with your credentials
- Tokens are stored in browser's localStorage for persistence

### 2. Creating Tasks

1. Click the **"+ New Task"** button in the sidebar
2. Fill in:
   - **Title** (required, max 100 characters)
   - **Description** (required, max 500 characters)
   - **Priority** (Low, Medium, High)
   - **Category** (optional, defaults to "General")
   - **Due Date** (optional)
3. Click **"Create Task"**

### 3. Managing Tasks

- **Mark Complete**: Click the checkbox next to a task
- **Edit**: Click the ✏️ button to modify task details
- **Delete**: Click the 🗑️ button to remove a task
- **Filter**: Use the sidebar filters to search and filter tasks

### 4. Filtering & Search

- **Search**: Find tasks by title or description
- **Priority Filter**: Show only High, Medium, or Low priority tasks
- **Show Completed**: Toggle to hide/show completed tasks
- **Reset Filters**: Clear all filters and view all tasks

## 🔐 Security Notes

⚠️ **Important**: The current implementation uses a simple SHA256 password hashing scheme suitable for development/learning purposes. For production:

1. Use industry-standard password hashing (bcrypt, argon2)
2. Implement HTTPS/SSL encryption
3. Use environment variables for JWT secrets
4. Add rate limiting for authentication endpoints
5. Implement proper CORS configuration

To change the JWT secret key in `app.py`:

```python
app.config['JWT_SECRET_KEY'] = 'your-long-random-secret-key'
```

## 📊 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/user/profile` - Get user profile (requires token)

### Tasks
- `GET /api/tasks` - Get all tasks (with optional filters)
- `POST /api/tasks` - Create new task
- `GET /api/tasks/<id>` - Get specific task
- `PUT /api/tasks/<id>` - Update task
- `PUT /api/tasks/<id>/complete` - Mark task complete
- `PUT /api/tasks/<id>/incomplete` - Mark task incomplete
- `DELETE /api/tasks/<id>` - Delete task

### Query Parameters (for GET /api/tasks)
- `category=<string>` - Filter by category
- `priority=HIGH|MEDIUM|LOW` - Filter by priority
- `search=<string>` - Search in title and description
- `completed=true|false` - Show/hide completed tasks

## 🎨 Customization

### Colors & Branding

Edit the CSS variables in `frontend/src/App.css`:

```css
:root {
  --primary-color: #6366f1;      /* Change main color */
  --secondary-color: #8b5cf6;    /* Change secondary color */
  --success-color: #10b981;      /* Change success color */
  --danger-color: #ef4444;       /* Change danger color */
  /* ... more colors ... */
}
```

### Application Title

- Frontend: Edit `<title>` in `frontend/public/index.html`
- Backend: Modify the header title in `frontend/src/pages/TasksPage.js`

## 🐛 Troubleshooting

### "Connection refused" error

- Make sure backend is running on port 5000
- Check that Flask app.py is executing without errors
- Verify CORS is properly configured

### "Invalid token" error

- Clear browser localStorage and login again
- Check that JWT_SECRET_KEY is consistent

### Frontend won't start

```bash
# Clear node modules and reinstall
rm -rf node_modules package-lock.json
npm install
npm start
```

### Port already in use

```bash
# Change backend port in app.py:
app.run(debug=True, port=5001)

# Change frontend port:
REACT_APP_API_URL=http://localhost:5001 npm start
```

## 📦 Data Storage

- **Users**: Stored in `users_data.json` in the backend directory
- **Tasks**: Stored in `tasks_data.json` in the backend directory
- Both files are automatically created and updated

### Backing Up Data

```bash
# Copy the JSON files to a safe location
cp users_data.json users_data_backup.json
cp tasks_data.json tasks_data_backup.json
```

## 🚀 Deployment

For production deployment, consider:

1. **Backend**: Deploy to Heroku, Railway, or PythonAnywhere
2. **Frontend**: Deploy to Vercel, Netlify, or GitHub Pages
3. **Database**: Migrate to PostgreSQL or MongoDB
4. **Security**: Add HTTPS, implement proper authentication

## 📝 License

This project is open source and available under the MIT License.

## 💡 Future Enhancements

- [ ] Task reminders and notifications
- [ ] Recurring tasks
- [ ] Task tags and subtasks
- [ ] Task comments and collaboration
- [ ] Dark mode
- [ ] Mobile app (React Native)
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Real-time updates (WebSockets)

## 🤝 Contributing

Contributions are welcome! Feel free to submit pull requests or open issues.

## 📞 Support

For issues or questions, please create an issue in the repository.

---

**Happy task managing! 📋✨**
