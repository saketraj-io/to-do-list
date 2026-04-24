# Setup Guide - Task Manager Full Stack App

Welcome to the Task Manager! This guide will walk you through setting up and running the application.

## ⚙️ System Requirements

- **Python** 3.8 or higher
- **Node.js** 14 or higher  
- **npm** 6 or higher (comes with Node.js)
- **Git** (optional, for version control)

## 🚀 Quick Start (Recommended)

### Windows Users:
```bash
# Double-click QUICK_START.bat in the project root
```

### macOS/Linux Users:
```bash
# Make the script executable (first time only)
chmod +x QUICK_START.sh

# Run the setup script
./QUICK_START.sh
```

This will automatically set up both backend and frontend.

---

## 📖 Manual Setup Instructions

### Step 1: Verify Prerequisites

Check that Python and Node.js are installed:

```bash
# Check Python
python --version
# or
python3 --version

# Check Node.js
node --version
npm --version
```

If any are missing, install them:
- Python: https://www.python.org/downloads/
- Node.js: https://nodejs.org/

### Step 2: Set Up Backend (Flask API)

```bash
# Navigate to backend directory
cd todo-list-python-master

# Create virtual environment
# On Windows:
python -m venv venv
venv\Scripts\activate

# On macOS/Linux:
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Set Up Frontend (React)

In a new terminal:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install
```

### Step 4: Run the Application

**Terminal 1 - Start Backend:**
```bash
cd todo-list-python-master

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Start Flask server
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000/
```

**Terminal 2 - Start Frontend:**
```bash
cd frontend

# Start React development server
npm start
```

The app will automatically open at `http://localhost:3000`

---

## ✅ Verification

If everything is set up correctly:

1. ✓ Backend is running at `http://localhost:5000`
2. ✓ Frontend opens at `http://localhost:3000`
3. ✓ You see the Task Manager login page
4. ✓ No error messages in terminal

---

## 🔧 Configuration

### Change Backend Port

Edit `todo-list-python-master/app.py`:

```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Change 5000 to desired port
```

### Change Frontend Port

Add to `frontend/.env`:

```
PORT=3001
```

---

## 📝 First Time Use

1. **Register an account:**
   - Username: anything you want (min 3 chars)
   - Email: your-email@example.com
   - Password: anything secure (min 6 chars)

2. **Create your first task:**
   - Click "+ New Task" button
   - Fill in title and description
   - Set priority and category
   - Click "Create Task"

3. **Manage tasks:**
   - Check the checkbox to mark complete
   - Use filters to search and organize
   - Click edit (✏️) to modify tasks
   - Click delete (🗑️) to remove tasks

---

## 🐛 Troubleshooting

### Backend Issues

**"ModuleNotFoundError: No module named 'flask'"**
```bash
# Make sure virtual environment is activated
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

**"Address already in use" (port 5000 is taken)**
```bash
# Find and stop the process, or use a different port:
# Edit app.py and change port=5000 to port=5001
python app.py
```

### Frontend Issues

**"npm: command not found"**
- Node.js/npm not installed properly
- Reinstall from https://nodejs.org/

**"Port 3000 already in use"**
```bash
# Kill the process or add to frontend/.env
PORT=3001
npm start
```

**Frontend won't load**
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
npm start
```

### Connection Issues

**"Connection refused" error when loading tasks**

1. Check backend is running:
   ```bash
   # Should see "Running on http://127.0.0.1:5000/"
   ```

2. Check CORS is enabled in `app.py`:
   ```python
   CORS(app)  # Should be present
   ```

3. Verify frontend API URL (should be `http://localhost:5000`)

### Data Issues

**"JSON decode error"** or corrupted data files

```bash
# Delete corrupted data files (they'll be recreated)
rm users_data.json
rm tasks_data.json

# Restart both services
```

---

## 📂 Project Structure

```
project/
├── todo-list-python-master/     # Backend (Flask)
│   ├── app.py                   # Main Flask app
│   ├── venv/                    # Virtual environment
│   ├── requirements.txt          # Python packages
│   ├── users_data.json          # User storage
│   └── tasks_data.json          # Task storage
│
├── frontend/                     # Frontend (React)
│   ├── src/                     # React source code
│   ├── public/                  # Static files
│   ├── package.json             # Node packages
│   └── node_modules/            # Dependencies
│
├── FULL_STACK_README.md         # Full documentation
├── QUICK_START.bat              # Windows quick setup
└── QUICK_START.sh               # macOS/Linux quick setup
```

---

## 💡 Development Tips

### Hot Reload
- **Frontend**: Changes saved automatically and refresh in browser
- **Backend**: Use `debug=True` in app.py for auto-reload

### Testing the API
Use tools like:
- **Postman**: https://www.postman.com/
- **Insomnia**: https://insomnia.rest/
- **curl**: Built-in command line

Example:
```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","email":"test@example.com","password":"password123"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"password123"}'
```

### Browser DevTools
- Use Chrome DevTools (F12) to inspect network requests
- Check Console tab for JavaScript errors
- Use Network tab to monitor API calls

---

## 🔄 Stopping the Application

**Gracefully stop services:**

- **Backend**: Press `Ctrl+C` in the terminal
- **Frontend**: Press `Ctrl+C` in the terminal

**Deactivate virtual environment (backend terminal):**
```bash
deactivate
```

---

## 📚 Next Steps

1. Explore the app features
2. Read [FULL_STACK_README.md](./FULL_STACK_README.md) for detailed documentation
3. Check the [API endpoints](./FULL_STACK_README.md#-api-endpoints)
4. Customize colors and styling in `frontend/src/App.css`

---

## ❓ Getting Help

If you encounter issues:

1. **Check the Troubleshooting section** above
2. **Read the error message carefully** - it usually tells you what's wrong
3. **Check console logs:**
   - Backend errors: Check the terminal running Flask
   - Frontend errors: Open browser DevTools (F12)
4. **Verify ports:** Make sure 5000 and 3000 are available

---

## 🎉 You're All Set!

Your Task Manager is now ready to use. Start organizing your tasks!

---

**Need help?** Check the [FULL_STACK_README.md](./FULL_STACK_README.md) for more detailed information.
