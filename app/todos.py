from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from . import db
from .models import Todo

# Correct Blueprint line
todos_bp = Blueprint('todos', __name__, url_prefix='/')

@todos_bp.route('/')
def index():
    """
    If user is logged in -> show their todos (index.html).
    If not logged in -> show public home/landing page (home.html).
    """
    if current_user.is_authenticated:
        todos = Todo.query.filter_by(user_id=current_user.id).all()
        return render_template('index.html', todos=todos)
    # not authenticated -> show landing page
    return render_template('home.html')


@todos_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        if not title:
            flash('Title is required')
            return redirect(url_for('todos.create'))
        todo = Todo(title=title, description=description, user_id=current_user.id)
        db.session.add(todo)
        db.session.commit()
        return redirect(url_for('todos.index'))
    return render_template('todo_form.html')


@todos_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    todo = Todo.query.get_or_404(id)
    if todo.user_id != current_user.id:
        flash('Access denied')
        return redirect(url_for('todos.index'))
    if request.method == 'POST':
        todo.title = request.form.get('title')
        todo.description = request.form.get('description')
        todo.done = bool(request.form.get('done'))
        db.session.commit()
        return redirect(url_for('todos.index'))
    return render_template('todo_form.html', todo=todo)


@todos_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    todo = Todo.query.get_or_404(id)
    if todo.user_id != current_user.id:
        flash('Access denied')
        return redirect(url_for('todos.index'))
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for('todos.index'))