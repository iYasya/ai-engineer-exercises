-- Slots and bookings, seeded with free slots (nine 30-minute slots from 09:00 UTC tomorrow, one
-- provider). The seed runs once, when the database is first created: `docker compose down -v` and
-- up again to re-seed relative to the new current_date.
CREATE TABLE slots (
    slot_id   text PRIMARY KEY,
    starts_at timestamptz NOT NULL,
    provider  text NOT NULL
);

CREATE TABLE bookings (
    booking_id    text PRIMARY KEY,
    slot_id       text NOT NULL REFERENCES slots (slot_id),
    customer_name text NOT NULL,
    status        text NOT NULL DEFAULT 'confirmed' CHECK (status IN ('confirmed', 'cancelled'))
);

-- One confirmed booking per slot.
CREATE UNIQUE INDEX one_confirmed_booking_per_slot ON bookings (slot_id) WHERE status = 'confirmed';

INSERT INTO slots (slot_id, starts_at, provider)
SELECT 'slot-' || i, (current_date + 1)::timestamp AT TIME ZONE 'UTC' + interval '9 hours'
       + i * interval '30 minutes', 'dr-smith'
FROM generate_series(0, 8) AS i;
