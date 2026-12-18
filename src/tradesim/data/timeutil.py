import pandas as pd


def to_utc(ts) -> pd.Timestamp:
    """Convert a timestamp to UTC, treating naive inputs as UTC."""
    timestamp = pd.Timestamp(ts)
    if timestamp.tz is None:
        return timestamp.tz_localize("UTC")
    return timestamp.tz_convert("UTC")


def to_eastern_display(ts) -> str:
    """Format Eastern time for display and reports only, never for logic or ordering."""
    return to_utc(ts).tz_convert("America/New_York").isoformat()
