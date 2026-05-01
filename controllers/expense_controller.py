from flask import Blueprint, render_template, request, redirect
from models import db
from models.expense_model import Expense

expense_bp = Blueprint("expense", __name__)

@expense_bp.route("/")
def index():
    expenses = Expense.query.all()
    total = sum(exp.amount for exp in expenses)
    return render_template("index.html", expenses=expenses, total=total)

@expense_bp.route("/add", methods=["GET", "POST"])
def add_expense():
    if request.method == "POST":
        expense = Expense(
            title=request.form["title"],
            category=request.form["category"],
            amount=float(request.form["amount"]),
            date=request.form["date"]
        )
        db.session.add(expense)
        db.session.commit()
        return redirect("/")
    return render_template("add.html")

@expense_bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_expense(id):
    expense = Expense.query.get_or_404(id)

    if request.method == "POST":
        expense.title = request.form["title"]
        expense.category = request.form["category"]
        expense.amount = float(request.form["amount"])
        expense.date = request.form["date"]

        db.session.commit()
        return redirect("/")

    return render_template("edit.html", expense=expense)

@expense_bp.route("/delete/<int:id>")
def delete_expense(id):
    expense = Expense.query.get_or_404(id)
    db.session.delete(expense)
    db.session.commit()
    return redirect("/")
