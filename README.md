# Task Tracker CLI

A lightweight, dependency-free Command Line Interface (CLI) application built in Python to manage everyday tasks. This project was built based on the [Task Tracker](https://roadmap.sh/projects/task-tracker) specification from `roadmap.sh`.

It demonstrates core software development concepts such as persistent file storage, JSON serialization/deserialization, CRUD operations, state management, and date-time handling using Python's standard library.

---

## 🚀 Features

- **Zero External Dependencies**: Powered entirely by native Python modules (`json`, `pathlib`, `datetime`).
- **Persistent JSON Storage**: Automatically initializes and updates a local `data.json` file to store task data across sessions.
- **Full CRUD Operations**:
  - **Create**: Add new tasks with automatic ID generation.
  - **Read**: View all tasks or filter by status (`Done`, `In progress`, `Not done`).
  - **Update**: Update task descriptions or change task progress status.
  - **Delete**: Remove tasks by their unique ID.
- **Timestamp Tracking**: Automatically attaches ISO-8601 formatted `createdAt` and `updatedAt` timestamps to tasks.

---

## 🛠️ Project Structure

```text
task-tracker/
├── main.py         # Main application logic & user interaction
├── data.json       # Task data storage file (generated automatically)
└── README.md       # Project documentation
```

---

## 📋 Data Model

Tasks are serialized as JSON objects with the following schema:

```json
{
    "id": 1,
    "description": "Complete Python project documentation",
    "status": "In progress",
    "createdAt": "2026-03-31T10:15:30.123456",
    "updatedAt": "2026-03-31T11:45:10.654321"
}
```

---

## 🏃 Getting Started

### Prerequisites

- Python 3.8 or higher installed on your system.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/task-tracker.git
   cd task-tracker
   ```

2. **Run the application:**
   ```bash
   python main.py
   ```

---

## 💡 Usage

Upon running `main.py`, you will be presented with a menu of available options:

```text
What do you want to do today:
1. Press 'A' to Add a task
2. Press 'U' to Update the task
3. Press 'D' to Delete a task
4. Press 'T' to list all the tasks
5. Press 'SD' to list all the Done tasks
6. Press 'SP' to list all In progress tasks
7. Press 'SN' to list all Not done tasks
```

### Examples

- **Adding a Task**: Press `A`, enter a description (e.g., "Review pull requests"), and set its initial status.
- **Listing Tasks**: Press `T` to print all tasks along with their IDs.
- **Filtering Tasks**: Press `SD`, `SP`, or `SN` to view tasks matching a specific status.

---

## 📈 Future Roadmap / Potential Improvements

- [ ] Add command-line arguments parsing (`argparse` or `sys.argv`) for direct execution without interactive prompts.
- [ ] Implement robust input validation and error handling for user inputs.
- [ ] Refactor procedural code into functional/modular components.
- [ ] Add automated unit tests using `pytest` or Python's built-in `unittest` module.

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).