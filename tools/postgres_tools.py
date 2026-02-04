from crewai.tools import tool
import psycopg2

PG_QUERIES = {
    "long_running_txns": """
        SELECT pid, usename, application_name,
               now() - xact_start AS transaction_duration,
               state, query
        FROM pg_stat_activity
        WHERE xact_start IS NOT NULL
        ORDER BY transaction_duration DESC
        LIMIT 5;
    """,

    "idle_in_txn": """
        SELECT pid, usename,
               now() - state_change AS idle_duration,
               query
        FROM pg_stat_activity
        WHERE state = 'idle in transaction'
        ORDER BY idle_duration DESC;
    """,

    "blocking_sessions": """
        SELECT blocked.pid AS blocked_pid,
               blocking.pid AS blocking_pid,
               blocking.query AS blocking_query
        FROM pg_stat_activity blocked
        JOIN pg_locks blocked_locks ON blocked_locks.pid = blocked.pid
        JOIN pg_locks blocking_locks
            ON blocking_locks.locktype = blocked_locks.locktype
        JOIN pg_stat_activity blocking
            ON blocking.pid = blocking_locks.pid
        WHERE NOT blocked_locks.granted;
    """,

    "replication_slots": """
        SELECT slot_name, active,
               pg_size_pretty(
                   pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)
               ) AS retained_wal
        FROM pg_replication_slots;
    """
}

@tool("PostgreSQL Diagnostic Tool")
def postgres_diagnostics(check_type: str) -> str:
    """
    Run predefined PostgreSQL diagnostic checks.
    """
    if check_type not in PG_QUERIES:
        return f"Invalid check type. Available: {list(PG_QUERIES.keys())}"

    conn = psycopg2.connect(
        host="localhost",
        database="Elerning",
        user="mangesh",
        password="Admin",
        port="5432"
    )

    cur = conn.cursor()
    cur.execute(PG_QUERIES[check_type])
    rows = cur.fetchall()

    cur.close()
    conn.close()

    return str(rows)
