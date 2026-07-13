from src.database import get_connection

def get_ts()-> list[dict[str, int|float|str]]:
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
        ORDER BY transaction_id;
        """
    )

    rows = cursor.fetchall()
    connection.close()

    return [dict(row) for row in rows]