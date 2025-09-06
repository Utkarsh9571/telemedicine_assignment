# Telemedicine API Backend

### Description

This is a Django-based REST API for a telemedicine application. It handles user authentication, appointment scheduling, and real-time communication for doctor and patient interactions.

### Features

- **User Management:** Secure registration, login, and profile management for both patients and doctors.
- **Authentication:** JWT (JSON Web Token) authentication for secure API access.
- **Appointment Management:** CRUD operations for appointments, allowing patients to book and view appointments.
- **Permissions:** Custom permissions to ensure users can only access their own data.
- **Real-Time Communication:** A WebSocket endpoint for real-time status updates (e.g., doctor online/offline status).
- **API Documentation:** Auto-generated interactive API documentation.
- **Unit Tests:** API tests to ensure functionality and prevent regressions.

### Technologies Used

- **Django:** 5.x
- **Django REST Framework:** 3.x
- **Django Channels:** 4.x
- **Simple JWT:** 5.x
- **DRF Spectacular:** 0.x
- **Database:** PostgreSQL

### Setup and Installation

1.  **Clone the repository:**
    ```sh
    git clone <your_repository_url>
    cd telemedicine_project
    ```
2.  **Create and activate a virtual environment:**
    ```sh
    python -m venv .venv
    .\.venv\Scripts\activate  # On Windows
    ```
3.  **Install dependencies:**
    ```sh
    pip install -r requirements.txt
    ```
    _(Note: If you don't have a `requirements.txt` file, you can create one by running: `pip freeze > requirements.txt`)_
4.  **Configure the database:**
    - Update your `telemedicine_project/settings.py` file with your PostgreSQL database credentials.
    - Ensure your PostgreSQL user has `CREATEDB` privileges.
5.  **Run migrations:**
    ```sh
    python manage.py makemigrations
    python manage.py migrate
    ```
6.  **Start the server:**
    - For normal API requests: `python manage.py runserver`
    - For WebSocket and API requests (recommended): `daphne telemedicine_project.asgi:application`

### API Endpoints

All endpoints are prefixed with `/api/`.

| Method        | Endpoint                  | Description                         | Authentication |
| :------------ | :------------------------ | :---------------------------------- | :------------- |
| `POST`        | `/api/users/register/`    | Register a new user                 | No             |
| `POST`        | `/api/token/`             | Get an access token (Login)         | No             |
| `POST`        | `/api/token/refresh/`     | Refresh an access token             | No             |
| `GET`         | `/api/users/me/`          | Get the logged-in user's profile    | Yes            |
| `PUT`/`PATCH` | `/api/users/me/`          | Update the logged-in user's profile | Yes            |
| `DELETE`      | `/api/users/me/`          | Delete the logged-in user's profile | Yes            |
| `GET`/`POST`  | `/api/appointments/`      | List/create appointments            | Yes            |
| `GET`         | `/api/appointments/<id>/` | Retrieve a single appointment       | Yes            |
| `PUT`/`PATCH` | `/api/appointments/<id>/` | Update an appointment               | Yes            |
| `DELETE`      | `/api/appointments/<id>/` | Delete an appointment               | Yes            |
| `GET`         | `/api/schema/swagger-ui/` | Interactive API documentation       | No             |
| `WS`          | `/ws/chat/<room_name>/`   | WebSocket for real-time chat        | No             |

### Running Tests

To run the API tests, use the following command:

```sh
python manage.py test
```
