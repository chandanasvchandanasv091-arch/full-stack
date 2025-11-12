# Smart Attendance System

This is a Smart Attendance System built using Django for the backend and a modern frontend framework. The system allows for efficient management of student attendance records, providing features for marking attendance, generating reports, and viewing attendance history.

## Features

- **User Authentication**: Secure login and registration for users.
- **Attendance Management**: Mark and manage attendance for students.
- **Dashboard**: Overview of attendance metrics and statistics.
- **Reports**: Generate detailed reports based on attendance data.
- **Responsive Design**: User-friendly interface that works on various devices.

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd smart-attendance-system
   ```

2. Set up the backend:
   - Navigate to the `backend` directory:
     ```
     cd backend
     ```
   - Install the required packages:
     ```
     pip install -r requirements.txt
     ```
   - Run migrations:
     ```
     python manage.py migrate
     ```
   - Create a superuser for the admin panel:
     ```
     python manage.py createsuperuser
     ```
   - Start the development server:
     ```
     python manage.py runserver
     ```

3. Set up the frontend:
   - Navigate to the `frontend` directory:
     ```
     cd frontend
     ```
   - Install the frontend dependencies:
     ```
     npm install
     ```
   - Start the frontend development server:
     ```
     npm start
     ```

## Usage

- Access the application at `http://127.0.0.1:8000` for the backend and `http://localhost:3000` for the frontend.
- Log in using the superuser credentials to access the admin panel and manage attendance records.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.