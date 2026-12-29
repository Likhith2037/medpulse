# MedPulse

A pharmacy inventory workspace with persistent records, branch permissions, stock control, imports, reports, and an inventory assistant.

## Run the tested local application

Requires **Python 3.10 or later**. It does not require npm, Docker, pip packages, or an internet connection.

1. Extract the ZIP and open the `medpulse` folder.
2. Open a terminal in that folder and run:

   ```bash
   python start.py
   ```

   On macOS/Linux, use `python3 start.py`. On Windows, you can double-click `Start_MedPulse.bat` instead.
3. Open **http://127.0.0.1:8000** in your browser.
4. Sign in with a demo account below. The manager account is prefilled.

| Account | Role | Scope | Password |
| --- | --- | --- | --- |
| manager.a@medpulse.local | Manager | Mumbai | Password123! |
| staff.a@medpulse.local | Staff | Mumbai | Password123! |
| manager.b@medpulse.local | Manager | Pune | Password123! |
| admin@medpulse.local | Admin | Both branches | Password123! |

The first run creates 12 sample products across two branches. Dates are relative to the first run. Changes persist in `local/data/medpulse.sqlite3`. Stop with Ctrl+C. Starting again keeps existing data.

If port 8000 is busy, run `python start.py --port 8001` and open http://127.0.0.1:8001. If a reset link mentions port 8000, replace it with your selected port.

## What works in local mode

- Responsive overview and inventory screens, dark mode, category stock chart.
- Search, category/status filters, sorting, and pagination.
- Managers/Admins can create, edit, archive, and upload product pictures.
- Staff can view their branch and adjust quantities. Cross-branch access is enforced by the server.
- Version checks reject stale updates; quantity cannot go negative.
- CSV imports report valid rows and row-specific errors, including duplicate SKUs.
- Complete branch-scoped PDF, Excel, and CSV exports.
- Local inventory assistant answers summary, low-stock, and expiry questions without an API key.
- Audit history and notification outbox for Admins.
- Low-stock notifications and a daily 06:00 IST digest **in the local outbox**, while the server is running.
- Password reset links delivered to the local Admin outbox, expiring after 15 minutes. Reset revokes existing sessions.

Local mode binds only to this computer. It is a development/demo application. Live exchange rates, weather, external AI, SMTP, and BullMQ are not connected in this edition. Weather is not a refrigerator sensor; no temperature safety decision should use this demo.

## Local data and backups

Create a consistent database backup while the application is running:

```bash
python local/backup.py
```

Copy `local/data/uploads/` separately if you want to retain product pictures. Backups are stored in `local/backups/`. To restore, stop the application, keep a copy of your current data, and replace `local/data/medpulse.sqlite3` with the desired backup. Remove old `medpulse.sqlite3-wal` and `medpulse.sqlite3-shm` files only after the process has stopped. Restore the matching uploaded-image folder as well. Backups contain account, session, and inventory data; keep them private.

For a larger demo dataset:

```bash
python start.py --seed-10k
```

This adds 10,000 sample records once. It does not replace existing products. There is no automatic merge/sync between the local SQLite edition and the PostgreSQL edition.

## Tests

From the `medpulse` folder:

```bash
python -m unittest discover -s local/tests -v
node --check local/web/app.js
```

The API suite uses only Python's standard library and temporary test databases. Node is only needed for the JavaScript syntax check.

Optional independent PDF/Excel validation uses `pypdf` and `openpyxl`:python -m pip install pypdf openpyxl
python local/check_exports.py

```bash
python local/check_exports.py
```

See `docs/MedPulse_Validation_Report.md` for the checks actually completed and their limits.

## Supplied React/Express Docker edition

`frontend/` and `backend/` contain the React/TypeScript and Express/Prisma implementation recovered from your attachment, with setup and correctness fixes. PostgreSQL, Redis, Mailpit, Nginx, HTTPS, migrations, and CI source are included.

**This edition was not compiled or run here:** npm package downloads returned HTTP 403, and Docker was unavailable. Treat it as source requiring installation and validation on your computer before use. The local edition above is the tested application.

Install/start Docker Desktop and OpenSSL, then run:

```bash
python scripts/setup-docker.py
```

The setup creates fresh local DB/JWT secrets when `.env` is absent, generates a localhost certificate, builds the containers, applies the initial migration, and seeds demo users. It does not replace an existing `.env`.

Open https://localhost. The browser will warn about the development self-signed certificate. Swagger is at https://localhost/api/docs and the Mailpit inbox is at http://localhost:8025. Keep demo credentials and Mailpit on a development computer.

After npm access is available, generate and commit dependency lockfiles, then use `npm ci` for repeatable builds. For a public deployment, finish dependency/build tests, review access control, replace demo accounts, configure real delivery and monitoring, and use a trusted certificate. No production readiness or performance guarantee is made.
