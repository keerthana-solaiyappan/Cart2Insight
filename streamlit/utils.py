
import pandas as pd


def convert_datetime_columns(df, columns):
    """Convert selected columns into datetime format."""
    df = df.copy()

    for column in columns:
        df[column] = pd.to_datetime(
            df[column], errors="coerce"
        )

    return df


def format_currency(value):
    """Format a number as Indian Rupees."""
    return f"₹{value:,.2f}"


def calculate_percentage(part, total):
    """Calculate percentage safely."""
    if total == 0:
        return 0

    return round((part / total) * 100, 2)
