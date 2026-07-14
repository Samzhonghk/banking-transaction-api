from src.database import get_connection

def get_ts(status: str|None=None, limit: int=10, offset: int = 0)-> list[dict[str, int|float|str]]:
    connection = get_connection()
    cursor = connection.cursor()

    if status is None:

        cursor.execute(
            """
            SELECT
                transaction_id,
                account_id,
                merchant_id,
                transaction_time,
                amount,
                currency,
                status,
                channel
            FROM transactions
            ORDER BY transaction_id
            LIMIT ? OFFSET ?;
            """,
            (limit, offset)
        )
    else:
        cursor.execute(
            """
            SELECT
                transaction_id,
                account_id,
                merchant_id,
                transaction_time,
                amount,
                currency,
                status,
                channel
            FROM transactions
            WHERE status = ?
            ORDER BY transaction_id
            LIMIT ? OFFSET ?;
            """,
            (status, limit, offset)
        )

    rows = cursor.fetchall()
    connection.close()

    return [dict(row) for row in rows]


def get_transaction_by_id(transaction_id: int) -> dict[str, int|str|float] | None:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT
            transaction_id,
            account_id,
            merchant_id,
            transaction_time,
            amount,
            currency,
            status,
            channel
        FROM transactions
        WHERE transaction_id = ?
        """,
        (transaction_id,),
    )

    row = cursor.fetchone()
    cursor.close()

    if row is None:
        return None
    
    return dict(row)

def get_transaction_summary()->dict[str, int|float]:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT
            count(*) as total_transactions,
            SUM(amount) as total_amount,
            AVG(amount) as average_amount
        FROM transactions
        """
    )

    row = cursor.fetchone()
    connection.close()
    return dict(row)

def get_transaction_summary_by_status()->list[dict[str, int|float]]:
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            status, 
            count(*) as transaction_count,
            SUM(amount) as total_amount
        FROM transactions
        GROUP BY status
        ORDER BY status
        """
    )

    rows = cursor.fetchall()
    connection.close()
    return [dict(row) for row in rows]