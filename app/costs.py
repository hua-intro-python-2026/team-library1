def  late_fee(days_late):
    """Calculates and returns the late fee for overdue books.  
    The fee is 0.20 euro per day up to a maximum of 5.00 euros"""
    if days_late>0:
        if days_late<25:
            return round(days_late*0.20,2)
        else:
            return 5.00
    else:
        return 0.0
