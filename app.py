from flask import Flask, render_template, request, redirect, url_for
from pathlib import Path
import json

app = Flask(__name__)
DATA_FILE = Path('tasks.json')


def load_tasks():
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding='utf-8'))


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding='utf-8')


@app.route('/')
def index():
    tasks = load_tasks()
    total = len(tasks)
    done = sum(1 for task in tasks if task['done'])
    pending = total - done
    progress = int((done / total) * 100) if total else 0
    return render_template('index.html', tasks=tasks, total=total, done=done, pending=pending, progress=progress)


@app.route('/add', methods=['POST'])
def add_task():
    title = request.form.get('title', '').strip()
    category = request.form.get('category', 'General').strip() or 'General'
    if title:
        tasks = load_tasks()
        tasks.append({'title': title, 'category': category, 'done': False})
        save_tasks(tasks)
    return redirect(url_for('index'))


@app.route('/toggle/<int:task_id>', methods=['POST'])
def toggle_task(task_id):
    tasks = load_tasks()
    if 0 <= task_id < len(tasks):
        tasks[task_id]['done'] = not tasks[task_id]['done']
        save_tasks(tasks)
    return redirect(url_for('index'))


@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    tasks = load_tasks()
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
        save_tasks(tasks)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
