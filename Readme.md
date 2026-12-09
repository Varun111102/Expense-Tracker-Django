# Expense Tracker (Django)

A simple personal expense tracker built with Django and SQLite. It lets you log daily expenses by category, see all entries sorted by date, and keep track of your total spending in ₹.

## What It Does

- **Add Expenses:** Log expenses with a title, amount (`₹`), category, date, and optional notes.
- **Categories:** Supports Food & Dining, Transport & Fuel, Bills & Utilities, Shopping, Entertainment, Hospital Medical Bills, and Other.
- **Total Calculation:** Uses Django's `Sum` aggregation to calculate total money spent automatically.
- **Expense History:** Lists all saved expenses from newest to oldest.
- **Delete Entries:** Remove any expense directly from the dashboard.
- **Admin Panel:** Manage expenses through Django's built-in `/admin/` dashboard.

## Architecture

```mermaid
flowchart TD

subgraph group_web_layer["Web layer"]
  node_root_urls["Root URLconf<br/>[urls.py]"]
  node_app_urls["App URLconf<br/>[urls.py]"]
  node_django_settings["Django settings<br/>[settings.py]"]
end

subgraph group_expense_app["Expense application"]
  node_home_view["Home view<br/>[views.py]"]
  node_delete_view["Delete view<br/>[views.py]"]
  node_home_template["Home template<br/>[home.html]"]
  node_django_admin["Django admin registration<br/>[admin.py]"]
end

subgraph group_persistence["Persistence"]
  node_expense_model["Expense model<br/>[models.py]"]
  node_sqlite_db[("SQLite database")]
end

node_user(("Browser user"))

node_user -->|"GET / POST requests"| node_root_urls
node_root_urls -->|"includes"| node_app_urls
node_root_urls -->|"routes to"| node_django_admin
node_app_urls -->|"routes to"| node_home_view
node_app_urls -->|"routes to"| node_delete_view
node_home_view -->|"creates & queries"| node_expense_model
node_home_view -->|"renders"| node_home_template
node_delete_view -->|"deletes via ORM"| node_expense_model
node_expense_model -->|"stored in"| node_sqlite_db
node_django_admin -->|"registers"| node_expense_model
node_home_template -->|"displays to"| node_user
node_django_settings -->|"configures"| node_root_urls
node_django_settings -->|"configures"| node_sqlite_db

click node_root_urls "https://github.com/Varun111102/Expense-Tracker-Django/blob/main/Expense_Traker/urls.py"
click node_app_urls "https://github.com/Varun111102/Expense-Tracker-Django/blob/main/Expenses/urls.py"
click node_django_settings "https://github.com/Varun111102/Expense-Tracker-Django/blob/main/Expense_Traker/settings.py"
click node_home_view "https://github.com/Varun111102/Expense-Tracker-Django/blob/main/Expenses/views.py"
click node_delete_view "https://github.com/Varun111102/Expense-Tracker-Django/blob/main/Expenses/views.py"
click node_home_template "https://github.com/Varun111102/Expense-Tracker-Django/blob/main/Expenses/templates/home.html"
click node_django_admin "https://github.com/Varun111102/Expense-Tracker-Django/blob/main/Expenses/admin.py"
click node_expense_model "https://github.com/Varun111102/Expense-Tracker-Django/blob/main/Expenses/models.py"

classDef toneBlue fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#172554
classDef toneAmber fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,color:#78350f
classDef toneMint fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#14532d
class node_root_urls,node_app_urls,node_django_settings,node_user toneBlue
class node_home_view,node_delete_view,node_home_template,node_django_admin toneAmber
class node_expense_model,node_sqlite_db toneMint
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
