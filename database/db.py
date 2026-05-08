import sqlite3
from config import config

PAID_STATUS_SQL = "status IN ('paid','delivery_failed','delivered')"
PAYABLE_STATUS_SQL = "status IN ('pending','payment_claimed')"


def get_conn():
    conn = sqlite3.connect(
        config.DB_PATH,
        timeout=max(config.DB_BUSY_TIMEOUT_MS, 1000) / 1000,
    )
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute(f"PRAGMA busy_timeout={max(config.DB_BUSY_TIMEOUT_MS, 1000)}")
    if config.DB_PATH != ":memory:":
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=NORMAL")
    return conn

def init_db():
    with get_conn() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            user_id      INTEGER PRIMARY KEY,
            username     TEXT,
            full_name    TEXT,
            lang         TEXT DEFAULT 'en',
            currency     TEXT DEFAULT 'USD',
            symbol       TEXT DEFAULT '$',
            country      TEXT DEFAULT '',
            lat          REAL,
            lon          REAL,
            ref_by       INTEGER,           -- кто пригласил
            ref_earnings REAL DEFAULT 0,    -- заработано с рефералов
            created_at   TEXT DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS orders (
            id             INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id        INTEGER NOT NULL,
            product_key    TEXT NOT NULL,
            product_label  TEXT NOT NULL,
            price_usd      REAL NOT NULL,
            price_local    TEXT,
            gateway        TEXT NOT NULL,
            status         TEXT DEFAULT 'pending',
            payment_id     TEXT,
            promo_code     TEXT,
            discount_pct   REAL DEFAULT 0,
            created_at     TEXT DEFAULT (datetime('now')),
            paid_at        TEXT
        );

        CREATE TABLE IF NOT EXISTS promo_codes (
            code         TEXT PRIMARY KEY,
            discount_pct REAL NOT NULL,
            max_uses     INTEGER DEFAULT 100,
            uses         INTEGER DEFAULT 0,
            active       INTEGER DEFAULT 1,
            created_at   TEXT DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS ref_transactions (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            ref_id     INTEGER NOT NULL,   -- кто получает
            from_id    INTEGER NOT NULL,   -- кто купил
            order_id   INTEGER NOT NULL,
            amount_usd REAL NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        );

        CREATE INDEX IF NOT EXISTS idx_orders_user_status
            ON orders(user_id, status);

        CREATE INDEX IF NOT EXISTS idx_orders_user_created
            ON orders(user_id, created_at);

        CREATE INDEX IF NOT EXISTS idx_orders_status_paid_at
            ON orders(status, paid_at);

        CREATE UNIQUE INDEX IF NOT EXISTS idx_orders_payment_id
            ON orders(payment_id)
            WHERE payment_id IS NOT NULL;

        CREATE UNIQUE INDEX IF NOT EXISTS uq_ref_transactions_order
            ON ref_transactions(order_id);
        """)

# ── USERS ─────────────────────────────────────────────────────────────────────

def upsert_user(user_id, username, full_name, lang="en",
                currency="USD", symbol="$", country="",
                lat=None, lon=None, ref_by=None):
    with get_conn() as conn:
        conn.execute("""
            INSERT INTO users (user_id,username,full_name,lang,currency,symbol,country,lat,lon,ref_by)
            VALUES (?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(user_id) DO UPDATE SET
                username=excluded.username,
                full_name=excluded.full_name,
                lang=excluded.lang,
                currency=excluded.currency,
                symbol=excluded.symbol,
                country=excluded.country,
                lat=COALESCE(excluded.lat, lat),
                lon=COALESCE(excluded.lon, lon)
        """, (user_id, username, full_name, lang, currency, symbol,
              country, lat, lon, ref_by))

def get_user(user_id):
    with get_conn() as conn:
        return conn.execute("SELECT * FROM users WHERE user_id=?", (user_id,)).fetchone()

def update_user_locale(user_id, lang, currency, symbol, country="", lat=None, lon=None):
    with get_conn() as conn:
        conn.execute("""
            UPDATE users SET lang=?,currency=?,symbol=?,country=?,
            lat=COALESCE(?,lat), lon=COALESCE(?,lon) WHERE user_id=?
        """, (lang, currency, symbol, country, lat, lon, user_id))

def get_user_count():
    with get_conn() as conn:
        return conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]

def get_all_user_ids():
    with get_conn() as conn:
        rows = conn.execute("SELECT user_id FROM users").fetchall()
        return [r["user_id"] for r in rows]

# ── ORDERS ────────────────────────────────────────────────────────────────────

def create_order(user_id, product_key, product_label, price_usd,
                 price_local, gateway, promo_code=None, discount_pct=0.0) -> int:
    with get_conn() as conn:
        cur = conn.execute("""
            INSERT INTO orders
            (user_id,product_key,product_label,price_usd,price_local,gateway,promo_code,discount_pct)
            VALUES (?,?,?,?,?,?,?,?)
        """, (user_id, product_key, product_label, price_usd,
              price_local, gateway, promo_code, discount_pct))
        return cur.lastrowid

def set_payment_id(order_id, payment_id):
    with get_conn() as conn:
        conn.execute("UPDATE orders SET payment_id=? WHERE id=?", (payment_id, order_id))

def mark_paid(order_id):
    with get_conn() as conn:
        order = conn.execute("SELECT * FROM orders WHERE id=?", (order_id,)).fetchone()
        if not order or order["status"] not in {"pending", "payment_claimed"}:
            return False
        if not _redeem_order_promo(conn, order):
            return False
        cur = conn.execute("""
            UPDATE orders
            SET status='paid', paid_at=COALESCE(paid_at, datetime('now'))
            WHERE id=? AND status IN ('pending','payment_claimed')
        """, (order_id,))
        return cur.rowcount == 1

def mark_paid_if_payable(order_id, user_id=None):
    with get_conn() as conn:
        order = conn.execute("SELECT * FROM orders WHERE id=?", (order_id,)).fetchone()
        if not order or order["status"] not in {"pending", "payment_claimed"}:
            return False
        if user_id is not None and order["user_id"] != user_id:
            return False
        if not _redeem_order_promo(conn, order):
            return False
        cur = conn.execute("""
            UPDATE orders
            SET status='paid', paid_at=COALESCE(paid_at, datetime('now'))
            WHERE id=? AND status IN ('pending','payment_claimed')
        """, (order_id,))
        return cur.rowcount == 1

def mark_payment_claimed(order_id):
    with get_conn() as conn:
        cur = conn.execute("""
            UPDATE orders
            SET status='payment_claimed'
            WHERE id=? AND status='pending'
        """, (order_id,))
        return cur.rowcount == 1

def mark_delivered(order_id):
    with get_conn() as conn:
        order = conn.execute("SELECT * FROM orders WHERE id=?", (order_id,)).fetchone()
        if not order or order["status"] not in {"payment_claimed", "paid", "delivery_failed"}:
            return False
        if order["status"] == "payment_claimed" and not _redeem_order_promo(conn, order):
            return False
        cur = conn.execute("""
            UPDATE orders
            SET status='delivered', paid_at=COALESCE(paid_at, datetime('now'))
            WHERE id=? AND status IN ('payment_claimed','paid','delivery_failed')
        """, (order_id,))
        return cur.rowcount == 1

def mark_delivery_failed(order_id):
    with get_conn() as conn:
        cur = conn.execute("""
            UPDATE orders
            SET status='delivery_failed', paid_at=COALESCE(paid_at, datetime('now'))
            WHERE id=? AND status='paid'
        """, (order_id,))
        return cur.rowcount == 1

def get_order(order_id):
    with get_conn() as conn:
        return conn.execute("SELECT * FROM orders WHERE id=?", (order_id,)).fetchone()

def get_user_orders(user_id):
    with get_conn() as conn:
        return conn.execute(
            "SELECT * FROM orders WHERE user_id=? ORDER BY created_at DESC LIMIT 10",
            (user_id,)
        ).fetchall()

def count_recent_orders(user_id, minutes=60) -> int:
    """Антифрод: сколько заказов за последние N минут."""
    with get_conn() as conn:
        row = conn.execute("""
            SELECT COUNT(*) FROM orders
            WHERE user_id=? AND created_at >= datetime('now', ? || ' minutes')
        """, (user_id, f"-{minutes}")).fetchone()
        return row[0]

# ── СТАТИСТИКА ────────────────────────────────────────────────────────────────

def get_stats():
    with get_conn() as conn:
        total_orders = conn.execute(f"SELECT COUNT(*) FROM orders WHERE {PAID_STATUS_SQL}").fetchone()[0]
        total_revenue = conn.execute(f"SELECT COALESCE(SUM(price_usd),0) FROM orders WHERE {PAID_STATUS_SQL}").fetchone()[0]
        today_revenue = conn.execute("""
            SELECT COALESCE(SUM(price_usd),0) FROM orders
            WHERE status IN ('paid','delivery_failed','delivered') AND DATE(paid_at)=DATE('now')
        """).fetchone()[0]
        week_revenue = conn.execute("""
            SELECT COALESCE(SUM(price_usd),0) FROM orders
            WHERE status IN ('paid','delivery_failed','delivered')
              AND paid_at >= datetime('now','-7 days')
        """).fetchone()[0]
        month_revenue = conn.execute("""
            SELECT COALESCE(SUM(price_usd),0) FROM orders
            WHERE status IN ('paid','delivery_failed','delivered')
              AND paid_at >= datetime('now','-30 days')
        """).fetchone()[0]
        users = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        return {
            "total_orders": total_orders,
            "total_revenue": round(total_revenue, 2),
            "today": round(today_revenue, 2),
            "week": round(week_revenue, 2),
            "month": round(month_revenue, 2),
            "users": users,
        }

# ── ПРОМОКОДЫ ────────────────────────────────────────────────────────────────

def get_promo(code: str):
    with get_conn() as conn:
        return conn.execute("""
            SELECT * FROM promo_codes
            WHERE code=? AND active=1 AND uses < max_uses
        """, (code.upper(),)).fetchone()

def _redeem_order_promo(conn, order) -> bool:
    code = order["promo_code"]
    if not code:
        return True
    cur = conn.execute("""
        UPDATE promo_codes
        SET uses=uses+1
        WHERE code=? AND active=1 AND uses < max_uses
    """, (code.upper(),))
    return cur.rowcount == 1

def use_promo(code: str):
    with get_conn() as conn:
        cur = conn.execute("""
            UPDATE promo_codes
            SET uses=uses+1
            WHERE code=? AND active=1 AND uses < max_uses
        """, (code.upper(),))
        return cur.rowcount == 1

def create_promo(code: str, discount_pct: float, max_uses: int = 100):
    with get_conn() as conn:
        conn.execute("""
            INSERT OR REPLACE INTO promo_codes (code, discount_pct, max_uses)
            VALUES (?,?,?)
        """, (code.upper(), discount_pct, max_uses))

# ── РЕФЕРАЛЫ ─────────────────────────────────────────────────────────────────

def add_ref_earning(ref_id, from_id, order_id, amount_usd):
    with get_conn() as conn:
        existing = conn.execute(
            "SELECT 1 FROM ref_transactions WHERE order_id=?",
            (order_id,)
        ).fetchone()
        if existing:
            return False
        conn.execute("""
            INSERT INTO ref_transactions (ref_id,from_id,order_id,amount_usd)
            VALUES (?,?,?,?)
        """, (ref_id, from_id, order_id, amount_usd))
        conn.execute("""
            UPDATE users SET ref_earnings=ref_earnings+? WHERE user_id=?
        """, (amount_usd, ref_id))
        return True

def get_ref_stats(user_id):
    with get_conn() as conn:
        count = conn.execute(
            "SELECT COUNT(DISTINCT from_id) FROM ref_transactions WHERE ref_id=?",
            (user_id,)
        ).fetchone()[0]
        earned = conn.execute(
            "SELECT COALESCE(SUM(amount_usd),0) FROM ref_transactions WHERE ref_id=?",
            (user_id,)
        ).fetchone()[0]
        return {"count": count, "earned": round(earned, 2)}
