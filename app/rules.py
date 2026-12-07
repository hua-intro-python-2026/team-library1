def is_late(days_kept, allowed_days):
    """Return True if days_kept is strictly greater than allowed_days, otherwise False."""
    if days_kept > allowed_days:
        return True
    return False