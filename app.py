from flask import Flask, g, render_template, request, redirect, url_for, session, flash
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / 'database' / 'school.db'

app = Flask(__name__)
app.secret_key = 'replace-with-a-secure-key'


def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DB_PATH)
        db.row_factory = sqlite3.Row
    return db


@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


def query_db(query, args=(), one=False):
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv


def login_required(role=None):
    def decorator(func):
        def wrapper(*args, **kwargs):
            if 'user' not in session:
                return redirect(url_for('login'))
            if role and session.get('role') != role:
                flash('Anda tidak memiliki akses ke halaman ini.', 'error')
                return redirect(url_for('login'))
            return func(*args, **kwargs)
        wrapper.__name__ = func.__name__
        return wrapper
    return decorator


@app.route('/')
def home():
    if 'user' in session:
        if session.get('role') == 'admin':
            return redirect(url_for('admin_dashboard'))
        return redirect(url_for('operator_dashboard'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        user = query_db('SELECT * FROM users WHERE username = ? AND password = ?', (username, password), one=True)
        if user:
            session['user'] = user['full_name']
            session['role'] = user['role']
            session['user_id'] = user['id']
            flash('Selamat datang, ' + user['full_name'], 'success')
            return redirect(url_for('home'))
        flash('Username atau password salah.', 'error')
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('Anda telah keluar.', 'success')
    return redirect(url_for('login'))


@app.route('/admin')
@login_required(role='admin')
def admin_dashboard():
    student_count = query_db('SELECT COUNT(*) AS total FROM students', one=True)['total']
    teacher_count = query_db('SELECT COUNT(*) AS total FROM teachers', one=True)['total']
    registration_count = query_db('SELECT COUNT(*) AS total FROM students WHERE status = ?', ('active',), one=True)['total']
    checklist_items = query_db('SELECT * FROM checklist_items ORDER BY id')
    return render_template(
        'admin_dashboard.html',
        student_count=student_count,
        teacher_count=teacher_count,
        registration_count=registration_count,
        checklist_items=checklist_items,
    )


@app.route('/operator')
@login_required(role='operator')
def operator_dashboard():
    student_count = query_db('SELECT COUNT(*) AS total FROM students', one=True)['total']
    teacher_count = query_db('SELECT COUNT(*) AS total FROM teachers', one=True)['total']
    recent_students = query_db('SELECT * FROM students ORDER BY id DESC LIMIT 5')
    return render_template(
        'operator_dashboard.html',
        student_count=student_count,
        teacher_count=teacher_count,
        recent_students=recent_students,
    )


@app.route('/operator/students')
@login_required(role='operator')
def operator_students():
    students = query_db('SELECT students.*, classes.name AS class_name, parents.full_name AS parent_name FROM students LEFT JOIN classes ON students.class_id = classes.id LEFT JOIN parents ON students.parent_id = parents.id ORDER BY students.full_name')
    return render_template('operator_students.html', students=students)


@app.route('/operator/teachers')
@login_required(role='operator')
def operator_teachers():
    teachers = query_db('SELECT * FROM teachers ORDER BY full_name')
    return render_template('operator_teachers.html', teachers=teachers)


@app.route('/operator/registrations', methods=['GET', 'POST'])
@login_required(role='operator')
def operator_registrations():
    if request.method == 'POST':
        nisn = request.form.get('nisn', '').strip()
        full_name = request.form.get('full_name', '').strip()
        birth_date = request.form.get('birth_date', '').strip()
        gender = request.form.get('gender', '').strip()
        class_id = request.form.get('class_id') or None
        address = request.form.get('address', '').strip()
        phone = request.form.get('phone', '').strip()
        if not nisn or not full_name:
            flash('NISN dan Nama Lengkap wajib diisi.', 'error')
        else:
            try:
                db = get_db()
                db.execute(
                    'INSERT INTO students (nisn, full_name, birth_date, gender, class_id, address, phone, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                    (nisn, full_name, birth_date or None, gender or None, class_id, address, phone, 'active')
                )
                db.commit()
                flash('Pendaftaran siswa baru berhasil disimpan.', 'success')
            except sqlite3.IntegrityError:
                flash('NISN sudah terdaftar. Gunakan NISN berbeda.', 'error')
    students = query_db('SELECT * FROM students ORDER BY id DESC LIMIT 10')
    classes = query_db('SELECT * FROM classes ORDER BY grade, name')
    return render_template('operator_registrations.html', students=students, classes=classes)


@app.route('/admin/students')
@login_required(role='admin')
def admin_students():
    students = query_db('SELECT students.*, classes.name AS class_name, parents.full_name AS parent_name FROM students LEFT JOIN classes ON students.class_id = classes.id LEFT JOIN parents ON students.parent_id = parents.id ORDER BY students.full_name')
    return render_template('admin_students.html', students=students)


@app.route('/admin/teachers')
@login_required(role='admin')
def admin_teachers():
    teachers = query_db('SELECT * FROM teachers ORDER BY full_name')
    return render_template('admin_teachers.html', teachers=teachers)


if __name__ == '__main__':
    app.run(debug=True)
