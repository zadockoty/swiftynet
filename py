import sqlite3
from fastapi import HTTPException

DB_PATH = "aetherlink.db"


def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS payment_intents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                checkout_request_id TEXT NOT NULL UNIQUE,
                merchant_request_id TEXT,
                provider TEXT NOT NULL DEFAULT 'mpesa',
                plan_key TEXT NOT NULL,
                email TEXT,
                phone TEXT NOT NULL,
                amount_kes INTEGER NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                mpesa_receipt TEXT,
                result_code INTEGER,
                result_desc TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS subscriptions (
                email TEXT PRIMARY KEY,
                plan_key TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'active',
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            );
        """)


@app.post("/api/payments/mpesa/callback")
async def mpesa_callback(request: Request):
    data = await request.json()
    stk = data.get("Body", {}).get("stkCallback", {})
    checkout_id = stk.get("CheckoutRequestID")
    if not checkout_id:
        return {"ResultCode": 0, "ResultDesc": "Accepted"}

    result_code = stk.get("ResultCode")
    result_desc = stk.get("ResultDesc")
    items = stk.get("CallbackMetadata", {}).get("Item", [])
    receipt = next((i.get("Value") for i in items if i.get("Name") == "MpesaReceiptNumber"), None)
    next_status = "paid" if result_code == 0 else ("cancelled" if result_code == 1032 else "failed")

    with get_db() as conn:
        row = conn.execute(
            "SELECT status, email, plan_key FROM payment_intents WHERE checkout_request_id = ?",
            (checkout_id,),
        ).fetchone()
        if not row or row["status"] == "paid":
            return {"ResultCode": 0, "ResultDesc": "Accepted"}

        conn.execute(
            """
            UPDATE payment_intents
            SET status = ?, mpesa_receipt = ?, result_code = ?, result_desc = ?, updated_at = CURRENT_TIMESTAMP
            WHERE checkout_request_id = ?
            """,
            (next_status, receipt, result_code, result_desc, checkout_id),
        )
        if next_status == "paid" and row["email"]:
            conn.execute(
                """
                INSERT INTO subscriptions (email, plan_key, status, updated_at)
                VALUES (?, ?, 'active', CURRENT_TIMESTAMP)
                ON CONFLICT(email) DO UPDATE SET
                    plan_key = excluded.plan_key,
                    status = 'active',
                    updated_at = CURRENT_TIMESTAMP
                """,
                (row["email"], row["plan_key"]),
            )

    return {"ResultCode": 0, "ResultDesc": "Accepted"}


@app.get("/api/payments/mpesa/status/{checkout_request_id}")
async def mpesa_status(checkout_request_id: str):
    with get_db() as conn:
        row = conn.execute(
            """
            SELECT checkout_request_id, plan_key, status, mpesa_receipt, result_desc, updated_at
            FROM payment_intents
            WHERE checkout_request_id = ?
            """,
            (checkout_request_id,),
        ).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Payment intent not found")
    return dict(row)
