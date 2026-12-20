CREATE TABLE IF NOT EXISTS payment_intents (
  id INTEGER PRIMARY KEY AUTOINCREMENT, -- use SERIAL PRIMARY KEY in Postgres
  checkout_request_id TEXT NOT NULL UNIQUE,
  merchant_request_id TEXT,
  provider TEXT NOT NULL DEFAULT 'mpesa',
  plan_key TEXT NOT NULL,
  email TEXT,
  phone TEXT NOT NULL,
  amount_kes INTEGER NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending', -- pending | paid | failed | cancelled | expired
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
