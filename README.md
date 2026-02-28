# Backend README - Nexus Fintech

This folder contains the Django REST backend for the Nexus Fintech application.  
It exposes a simple JSON API that the React frontend consumes and is designed to be
self‑contained for development or production deployment.

---

## 🧩 Overview

- **Framework:** Django 6.0 + Django REST Framework
- **Authentication:** JWT (djangorestframework-simplejwt)
- **Database:** SQLite (development), compatible with PostgreSQL for production
- **Apps:** `accounts` (users, wallets) and `transactions` (deposits, withdrawals, transfers)
- **Business logic:** mostly inside `transactions/services.py` so views remain thin.

---

## 🚀 Quick start (local development)

1. **Create a virtual environment** and activate it:

   ```bash
   cd bank_backend
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   # if requirements.txt does not exist, manually install:
   pip install django djangorestframework djangorestframework-simplejwt django-cors-headers django-filter
   ```

3. **Apply migrations** and create a superuser:

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. **Run the development server**:

   ```bash
   python manage.py runserver
   ```

   The API will be available at `http://127.0.0.1:8000/`.

5. **Use the admin interface** at `http://127.0.0.1:8000/admin` to inspect users, wallets, and
   transactions.

> Tip: use the `bank_backend/accounts/fixtures/` directory or create users directly via admin for quick testing.

---

## ⚙️ Configuration

The primary settings file is `bank_backend/settings.py`. Some important settings:

- `SECRET_KEY` – set via environment variable in production
- `DEBUG` – should be `False` in production
- `ALLOWED_HOSTS` – list of hostnames/IPs
- `DATABASES` – uses SQLite by default; set `ENGINE` to `django.db.backends.postgresql` for PG
- `CORS_ALLOWED_ORIGINS` – add your frontend origin (e.g. `http://localhost:5173`)

Additional environment variables:

| Name            | Purpose                                  |
| --------------- | ---------------------------------------- |
| `DJANGO_SECRET` | Django secret key                        |
| `DATABASE_URL`  | Optional database URL for 12‑factor apps |

---

## 📦 Apps & Endpoints

### `accounts`

- `POST /api/register/` – create a new user (username, password)
- `POST /api/token/` – obtain JWT access & refresh tokens
- `GET /api/account/` – retrieve wallet details (requires auth)
- `POST /api/change-password/` – change current user's password
- `GET /api/balance/` – return current balance
- `POST /api/forgot-password/` – placeholder; logs request

### `transactions`

- `POST /api/deposit/` – add funds to wallet
- `POST /api/withdraw/` – subtract funds
- `POST /api/transfer/` – send funds to another user by username
- `GET /api/transactions/` – list current user's transactions

Refer to [API_ENDPOINTS.md](../API_ENDPOINTS.md) at the project root for full examples.

---

## 🔒 Permissions

- Most endpoints require the user to be authenticated via JWT.
- The `RegisterView`, `LoginView`, and `ForgotPasswordView` have `AllowAny`.
- Custom permission classes are defined in `accounts/permissions.py` for future expansion.

---

## 🧪 Testing

Backend tests live alongside each app. Run them with:

```bash
python manage.py test
```

Existing tests cover:

- User registration/login flows
- Deposit/withdraw/transfer business rules
- Error conditions (insufficient funds, non-existent accounts)

Add new tests whenever you introduce behavior changes.

---

## ✅ Deployment notes

- Swap SQLite for PostgreSQL in production; adjust `DATABASES` accordingly.
- Set up a proper `STATIC_ROOT` and run `collectstatic` if using Django templates.
- Use `gunicorn` or `uvicorn` behind a reverse proxy (nginx, Caddy, etc.).
- Ensure environment variables are securely provided (e.g. via `.env` or your hosting provider).
- Run `python manage.py migrate` on deploy and restart the application.

For detailed hosting instructions, see the root-level [DEPLOYMENT.md](../DEPLOYMENT.md).

---

## 👩‍💻 Development tips

- Business logic is centralized in `transactions/services.py` – keep views simple.
- Use `python manage.py shell` to interact with models (`from accounts.models import Wallet`).
- Use Django's admin to manually adjust balances or inspect data during testing.
- If adding a new endpoint, remember to update `API_ENDPOINTS.md` and the React API layer (`nexus-fintech-frontend/src/api`).

---

Feel free to explore the rest of the repository; the backend is intentionally minimal and
should be straightforward to extend. Happy coding! 🛠️
