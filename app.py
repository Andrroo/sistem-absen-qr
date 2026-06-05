import base64
import csv
import os
import sqlite3
import uuid
from datetime import datetime, timedelta
from io import BytesIO, StringIO

from flask import Flask, flash, g, redirect, render_template, request, url_for, send_file, session
import qrcode
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from dotenv import load_dotenv

# Load environment variables dari .env file
load_dotenv()

app = Flask(__name__)
app.secret_key = "dev-secret-qr-attendance"
DATABASE = os.path.join(os.path.dirname(__file__), "attendance.db")
APP_URL = os.environ.get("APP_URL")
PUBLIC_URL = os.environ.get("PUBLIC_URL")
DEFAULT_SESSION_ID = "default-session"
DEFAULT_SESSION_NAME = "Absensi Harian"
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")  # Ubah dengan password yang lebih aman

SQL_INIT = """
CREATE TABLE IF NOT EXISTS sessions (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT NOT NULL,
    student_id TEXT NOT NULL,
    student_name TEXT,
    timestamp TEXT NOT NULL,
    FOREIGN KEY(session_id) REFERENCES sessions(id)
);
"""


def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
        g._database = db
    return db


def init_db():
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)
    with sqlite3.connect(DATABASE) as db:
        db.executescript(SQL_INIT)
        db.execute(
            "INSERT OR IGNORE INTO sessions (id, name, created_at) VALUES (?, ?, ?)",
            (DEFAULT_SESSION_ID, DEFAULT_SESSION_NAME, jakarta_now_iso()),
        )
        db.commit()


ID_DAY_NAMES = [
    "Senin",
    "Selasa",
    "Rabu",
    "Kamis",
    "Jumat",
    "Sabtu",
    "Minggu",
]

ID_MONTH_NAMES = [
    "",
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
]


def jakarta_now_iso() -> str:
    utc_now = datetime.utcnow()
    jakarta_now = utc_now + timedelta(hours=7)
    return jakarta_now.replace(microsecond=0).isoformat() + "+07:00"


def format_indonesian_date(dt: datetime) -> str:
    day_name = ID_DAY_NAMES[dt.weekday()]
    month_name = ID_MONTH_NAMES[dt.month]
    return f"{day_name}, {dt.day:02d} {month_name} {dt.year}"


def query_db(query, args=(), one=False):
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv


def generate_qr_data_uri(data: str) -> str:
    qr = qrcode.make(data)
    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")
    return f"data:image/png;base64,{encoded}"


# Pastikan database terinisialisasi saat aplikasi dinyalakan.
init_db()


def login_required_admin(f):
    """Decorator untuk melindungi halaman admin"""
    def decorated_function(*args, **kwargs):
        if "admin_logged_in" not in session:
            flash("Anda harus login sebagai admin terlebih dahulu.", "warning")
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function


@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()


@app.route("/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        password = request.form.get("password", "")
        if password == ADMIN_PASSWORD:
            session["admin_logged_in"] = True
            flash("Login berhasil!", "success")
            return redirect(url_for("admin_dashboard"))
        else:
            flash("Password salah.", "danger")
    return render_template("login.html")


@app.route("/logout")
def admin_logout():
    session.clear()
    flash("Anda telah logout.", "info")
    return redirect(url_for("admin_login"))


@app.route("/admin")
@login_required_admin
def admin_dashboard():
    selected_month = request.args.get("month", "")
    
    # Ambil semua data absensi
    all_attendance = query_db(
        "SELECT * FROM attendance WHERE session_id = ? ORDER BY timestamp DESC",
        (DEFAULT_SESSION_ID,),
    )
    
    # Jika ada filter bulan, filter sesuai bulan/tahun
    if selected_month:
        filtered = [a for a in all_attendance if a["timestamp"].startswith(selected_month)]
    else:
        filtered = all_attendance
    
    # Kelompokkan per bulan untuk dropdown
    months_available = set()
    for a in all_attendance:
        month_key = a["timestamp"][:7]  # YYYY-MM
        months_available.add(month_key)
    
    months_available = sorted(list(months_available), reverse=True)
    
    current_time = datetime.utcnow() + timedelta(hours=7)
    
    return render_template(
        "admin_dashboard.html",
        attendance=filtered,
        months=months_available,
        selected_month=selected_month,
        current_date=format_indonesian_date(current_time),
        attendee_count=len(filtered),
    )


@app.route("/")
def index():
    # Landing page - arahkan ke admin atau user
    if "admin_logged_in" in session:
        return redirect(url_for("admin_dashboard"))
    return redirect(url_for("attend"))


@app.route("/scan")
def scan():
    return render_template("scan.html")


@app.route("/attend", methods=["GET", "POST"])
def attend():
    if request.method == "POST":
        student_name = request.form.get("student_name", "").strip()
        if not student_name:
            flash("Nama harus diisi.", "danger")
            return redirect(url_for("attend"))

        student_id = str(uuid.uuid4())
        timestamp = jakarta_now_iso()
        db = get_db()
        db.execute(
            "INSERT INTO attendance (session_id, student_id, student_name, timestamp) VALUES (?, ?, ?, ?)",
            (DEFAULT_SESSION_ID, student_id, student_name, timestamp),
        )
        db.commit()
        flash("Absensi berhasil dicatat.", "success")
        return redirect(url_for("attend"))

    attendee_count = query_db(
        "SELECT COUNT(*) AS total FROM attendance WHERE session_id = ?",
        (DEFAULT_SESSION_ID,),
        one=True,
    )["total"]
    
    # Generate QR code untuk user
    base_url = PUBLIC_URL or APP_URL or request.host_url.rstrip("/")
    if isinstance(base_url, str):
        base_url = base_url.rstrip("/")
    qr_text = base_url + url_for("attend")
    qr_code = generate_qr_data_uri(qr_text)
    
    return render_template("attend.html", attendee_count=attendee_count, qr_code=qr_code, qr_text=qr_text)


@app.route("/attendance")
def attendance_report():
    attendance = query_db(
        "SELECT * FROM attendance WHERE session_id = ? ORDER BY timestamp DESC",
        (DEFAULT_SESSION_ID,),
    )
    current_time = datetime.utcnow() + timedelta(hours=7)
    return render_template(
        "attendance.html",
        attendance=attendance,
        current_date=format_indonesian_date(current_time),
        current_time=current_time.strftime("%H:%M:%S"),
    )


@app.route("/export/csv")
@login_required_admin
def export_csv():
    selected_month = request.args.get("month", "")
    
    attendance = query_db(
        "SELECT * FROM attendance WHERE session_id = ? ORDER BY timestamp DESC",
        (DEFAULT_SESSION_ID,),
    )
    
    # Filter per bulan jika ada
    if selected_month:
        attendance = [a for a in attendance if a["timestamp"].startswith(selected_month)]
    
    current_time = datetime.utcnow() + timedelta(hours=7)
    date_str = selected_month if selected_month else current_time.strftime('%Y-%m')
    
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["No", "Nama", "ID Absensi", "Waktu"])
    
    for idx, item in enumerate(attendance, 1):
        writer.writerow([
            idx,
            item["student_name"] or "-",
            item["student_id"],
            item["timestamp"],
        ])
    
    output.seek(0)
    return send_file(
        BytesIO(output.getvalue().encode()),
        mimetype="text/csv",
        as_attachment=True,
        download_name=f"absensi_{date_str}.csv"
    )

@app.route("/export/excel")
@login_required_admin
def export_excel():
    selected_month = request.args.get("month", "")
    
    attendance = query_db(
        "SELECT * FROM attendance WHERE session_id = ? ORDER BY timestamp DESC",
        (DEFAULT_SESSION_ID,),
    )
    
    # Filter per bulan jika ada
    if selected_month:
        attendance = [a for a in attendance if a["timestamp"].startswith(selected_month)]
    
    current_time = datetime.utcnow() + timedelta(hours=7)
    date_str = selected_month if selected_month else current_time.strftime('%Y-%m')
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Absensi"
    
    # Header
    headers = ["No", "Nama", "ID Absensi", "Waktu"]
    ws.append(headers)
    
    # Style header
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # Data
    for idx, item in enumerate(attendance, 1):
        ws.append([
            idx,
            item["student_name"] or "-",
            item["student_id"],
            item["timestamp"],
        ])
    
    # Adjust column widths
    ws.column_dimensions["A"].width = 5
    ws.column_dimensions["B"].width = 25
    ws.column_dimensions["C"].width = 36
    ws.column_dimensions["D"].width = 30
    
    output = BytesIO()
    wb.save(output)
    output.seek(0)
    
    return send_file(
        output,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        as_attachment=True,
        download_name=f"absensi_{date_str}.xlsx"
    )


if __name__ == "__main__":
    import os
    debug = os.environ.get("FLASK_ENV") == "development"
    app.run(debug=debug, host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
