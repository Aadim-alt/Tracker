# Expense Tracker

A simple web application to track daily expenses, categorize them, and generate visual reports.

## Features

- Add, edit, and delete expenses
- Categorize expenses (Food, Transportation, Entertainment, etc.)
- View all expenses in a table
- Generate reports with charts:
  - Pie chart for expenses by category
  - Line chart for daily expenses
- Responsive design using Bootstrap

## Tech Stack

- **Backend**: Python Flask
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML, CSS, Bootstrap, Chart.js
- **Deployment**: Ready for deployment on Heroku, Vercel, or any Python web host

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/aadim-alt/Tracker.git
   cd expense-tracker
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate #i use linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python app.py
   ```

5. Open your browser and go to `http://localhost:5000`

## Usage

- **Home**: View all your expenses in a table
- **Add Expense**: Add a new expense with date, amount, category, and description
- **Edit/Delete**: Modify or remove existing expenses
- **Reports**: View visual charts of your spending patterns

## Project Structure

```
expense-tracker/
├── app.py                 # Main Flask application
├── models.py              # Database models
├── requirements.txt       # Python dependencies
├── templates/             # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── add_expense.html
│   ├── edit_expense.html
│   └── reports.html
├── static/                # Static files
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── charts.js
└── README.md
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
