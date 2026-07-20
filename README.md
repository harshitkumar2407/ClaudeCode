# Task Management Web App

A simple yet complete task management application with a web UI and REST API backend.

## Features

### Web UI (Static Files)
- Add, view, and delete tasks
- Mark tasks as complete/incomplete
- Automatic local storage persistence
- Responsive mobile-friendly design
- Clean modern interface with gradient styling

### REST API
- Full CRUD operations for tasks
- Input validation and error handling
- JSON-based request/response format
- Task timestamps and metadata
- Health check endpoint

## Project Structure

```
.
├── index.html       # Web UI - main page
├── style.css        # Web UI - styling
├── app.js           # Web UI - client-side logic
├── api.py           # REST API backend
├── README.md        # This file
└── tasks.json       # Data storage (auto-generated)
```

## Setup & Installation

### Prerequisites
- Python 3.7+
- Flask (`pip install flask`)

### Install Dependencies

```bash
pip install flask
```

### Running the Application

#### Start the REST API Server

```bash
python api.py
```

The API will run on `http://localhost:5000`

#### Access the Web UI

In another terminal, start the static file server:

```bash
python3 -m http.server 8000
```

Open your browser and go to `http://localhost:8000`

## REST API Endpoints

### 1. Get All Tasks
```
GET /tasks
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false,
      "created_at": "2026-07-20T10:30:45.123456",
      "updated_at": "2026-07-20T10:30:45.123456"
    }
  ],
  "count": 1
}
```

### 2. Create a Task
```
POST /tasks
Content-Type: application/json

{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread"
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "message": "Task created successfully",
  "data": {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false,
    "created_at": "2026-07-20T10:30:45.123456",
    "updated_at": "2026-07-20T10:30:45.123456"
  }
}
```

### 3. Get a Single Task
```
GET /tasks/:id
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false,
    "created_at": "2026-07-20T10:30:45.123456",
    "updated_at": "2026-07-20T10:30:45.123456"
  }
}
```

### 4. Update a Task
```
PUT /tasks/:id
Content-Type: application/json

{
  "title": "Buy groceries and cook",
  "description": "Updated description",
  "completed": true
}
```

**Response:**
```json
{
  "success": true,
  "message": "Task updated successfully",
  "data": {
    "id": 1,
    "title": "Buy groceries and cook",
    "description": "Updated description",
    "completed": true,
    "created_at": "2026-07-20T10:30:45.123456",
    "updated_at": "2026-07-20T10:30:46.654321"
  }
}
```

### 5. Delete a Task
```
DELETE /tasks/:id
```

**Response:**
```json
{
  "success": true,
  "message": "Task with ID 1 deleted successfully"
}
```

### 6. Health Check
```
GET /health
```

**Response:**
```json
{
  "success": true,
  "status": "API is running"
}
```

## Error Handling

The API returns appropriate HTTP status codes:

- **200 OK** - Successful GET/PUT requests
- **201 Created** - Successful POST request
- **400 Bad Request** - Invalid input or missing required fields
- **404 Not Found** - Task ID doesn't exist
- **405 Method Not Allowed** - Wrong HTTP method
- **500 Internal Server Error** - Server-side error

### Error Response Format
```json
{
  "success": false,
  "error": "Description of what went wrong"
}
```

## Input Validation

### Task Title
- ✓ Required field
- ✓ Must be a string
- ✓ Cannot be empty
- ✓ Maximum 200 characters

### Task Description
- ✓ Optional field
- ✓ Must be a string (if provided)

### Task Completed
- ✓ Optional field
- ✓ Must be a boolean (true/false)

## Testing with cURL

```bash
# Get all tasks
curl http://localhost:5000/tasks

# Create a task
curl -X POST http://localhost:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk and eggs"}'

# Get single task
curl http://localhost:5000/tasks/1

# Update a task
curl -X PUT http://localhost:5000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Delete a task
curl -X DELETE http://localhost:5000/tasks/1

# Health check
curl http://localhost:5000/health
```

## Data Persistence

Tasks are automatically saved to `tasks.json` file in the project directory. The file is created automatically on the first task creation.

## Notes

- The web UI stores tasks in browser localStorage (separate from API)
- The REST API uses a JSON file for persistence
- Task IDs are auto-incremented integers
- All timestamps are in ISO 8601 format
- The API includes comprehensive error messages for debugging

## Future Enhancements

- Database integration (SQLite, PostgreSQL)
- User authentication and authorization
- Task categories/tags
- Due dates and reminders
- Task priority levels
- Sync between web UI and REST API
