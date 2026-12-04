
import mysql.connector


def get_connection(host, user, password, database):
    """Create a MySQL database connection."""
    return mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database=database,
        port=3306
    )
