# project-try

Aplikasi manajemen web sekolah dengan role `admin` dan `operator`.

## Struktur Aplikasi

- `app.py` — backend Flask untuk login, dashboard admin/operator, pendaftaran, dan pencatatan data.
- `database/schema.sql` — skema database SQLite.
- `database/seed.sql` — data awal untuk admin, operator, guru, siswa, dan checklist.
- `init_db.py` — inisialisasi database `school.db`.
- `templates/` — halaman HTML untuk admin, operator, dan login.
- `static/styles.css` — styling modern untuk tampilan admin/operator.

## Cara Menjalankan

1. Siapkan virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependensi:
   ```bash
   pip install -r requirements.txt
   ```
3. Inisialisasi database:
   ```bash
   python3 init_db.py
   ```
4. Jalankan aplikasi:
   ```bash
   python3 app.py
   ```
5. Akses aplikasi di browser:
   ```
   http://127.0.0.1:5000
   ```

## Akun Contoh

- Admin: `admin` / `admin123`
- Operator: `operator` / `operator123`
