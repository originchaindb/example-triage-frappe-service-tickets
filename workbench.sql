-- Triage Frappe service tickets
-- Run each statement separately in a fresh development database.

CREATE TABLE unishop.issues (id TEXT PRIMARY KEY, state TEXT, priority TEXT);

INSERT INTO unishop.issues VALUES ('I1', 'Open', 'High'), ('I2', 'Closed', 'High'), ('I3', 'Open', 'Low'), ('I4', 'Open', 'High');

SELECT id, state, priority
FROM unishop.issues
ORDER BY id;

SELECT id
FROM unishop.issues
WHERE state = 'Open'
AND priority = 'High'
ORDER BY id;
