# Expense Tracker (Django)

A simple personal expense tracker built with Django and SQLite. It lets you log daily expenses by category, see all entries sorted by date, and keep track of your total spending in ₹.

## What It Does

- **Add Expenses:** Log expenses with a title, amount (`₹`), category, date, and optional notes.
- **Categories:** Supports Food & Dining, Transport & Fuel, Bills & Utilities, Shopping, Entertainment, Hospital Medical Bills, and Other.
- **Total Calculation:** Uses Django's `Sum` aggregation to calculate total money spent automatically.
- **Expense History:** Lists all saved expenses from newest to oldest.
- **Delete Entries:** Remove any expense directly from the dashboard.
- **Admin Panel:** Manage expenses through Django's built-in `/admin/` dashboard.

## Request Flow

```mermaid
flowchart LR
    User([Browser]) -->|GET / POST /| RootURLs["Expense_Traker/urls.py"]
    RootURLs --> AppURLs["Expenses/urls.py"]
    RootURLs -->|/admin/| Admin["Django Admin"]
    AppURLs -->|root or delete/id/| Views["Expenses/views.py"]
    Views <-->|ORM Queries| Model["Expenses/models.py"]
    Model <--> DB[(SQLite)]
    Views --> Template["templates/home.html"]
    Template --> User
```

## Project Layout

```text
Expense-Tracker-Django/
├── Expense_Traker/        # Project settings and root URLs
├── Expenses/              # Main app (models, views, urls, templates)
│   └── templates/
│       └── home.html
├── manage.py
└── README.md
```

## Routes

| Method | URL | View | Purpose |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | `home` | Shows all expenses and total spent (`₹`) |
| `POST` | `/` | `home` | Saves a new expense and reloads `/` |
| `GET` | `/delete/<int:id>/` | `delete_expense` | Deletes an expense by ID and redirects to `/` |
| `GET` | `/admin/` | Django Admin | Built-in admin panel |

## Database Model (`Expense`)

- `title` (`CharField`, max 100 chars)
- `amount` (`DecimalField`, up to 10 digits, 2 decimal places)
- `category` (`CharField`, predefined choices, defaults to `Other`)
- `date` (`DateField`)
- `notes` (`TextField`, optional)

## How to Run Locally

1. **Clone the repo**
   ```bash
   git clone https://github.com/Varun111102/Expense-Tracker-Django.git
   cd Expense-Tracker-Django
   ```

2. **Set up a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   # source venv/bin/activate # macOS/Linux
   ```

3. **Install Django**
   ```bash
   pip install django
   ```

4. **Run migrations and start the server**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

5. Open `http://127.0.0.1:8000/` in your browser.
