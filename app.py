from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Expense
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'  # Change this in production
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///expenses.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create database tables
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    expenses = Expense.query.order_by(Expense.date.desc()).all()
    return render_template('index.html', expenses=expenses)

@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    if request.method == 'POST':
        date_str = request.form['date']
        amount = float(request.form['amount'])
        category = request.form['category']
        description = request.form.get('description', '')

        date = datetime.strptime(date_str, '%Y-%m-%d').date()

        expense = Expense(date=date, amount=amount, category=category, description=description)
        db.session.add(expense)
        db.session.commit()

        flash('Expense added successfully!', 'success')
        return redirect(url_for('index'))

    return render_template('add_expense.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_expense(id):
    expense = Expense.query.get_or_404(id)
    if request.method == 'POST':
        expense.date = datetime.strptime(request.form['date'], '%Y-%m-%d').date()
        expense.amount = float(request.form['amount'])
        expense.category = request.form['category']
        expense.description = request.form.get('description', '')

        db.session.commit()
        flash('Expense updated successfully!', 'success')
        return redirect(url_for('index'))

    return render_template('edit_expense.html', expense=expense)

@app.route('/delete/<int:id>')
def delete_expense(id):
    expense = Expense.query.get_or_404(id)
    db.session.delete(expense)
    db.session.commit()
    flash('Expense deleted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/reports')
def reports():
    # Get data for charts
    expenses = Expense.query.all()

    # Category totals
    category_totals = {}
    for expense in expenses:
        category_totals[expense.category] = category_totals.get(expense.category, 0) + expense.amount

    # Daily totals for the last 30 days
    daily_totals = {}
    for expense in expenses:
        date_str = expense.date.strftime('%Y-%m-%d')
        daily_totals[date_str] = daily_totals.get(date_str, 0) + expense.amount

    # Sort daily totals by date
    sorted_daily = sorted(daily_totals.items())

    total_expenses = sum(expense.amount for expense in expenses)
    num_expenses = len(expenses)

    return render_template('reports.html', category_totals=category_totals, daily_totals=sorted_daily, total_expenses=total_expenses, num_expenses=num_expenses)

if __name__ == '__main__':
    app.run(debug=True)
