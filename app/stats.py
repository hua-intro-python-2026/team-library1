def total_late_fees(loans, allowed_days):
    """"Returns the total late fee that is calculated from the list of loans.
    The fee is 0.20 euro per day up to a maximum of 5.00 euros per loan, rounded to two decimals"""
    total=0.0
    if loans==[]:
        return total
    else:
        for l in loans:
            if l.get("days_kept")>allowed_days:
                if (l.get("days_kept")-allowed_days)>=25:
                    total+=5.0
                else:
                    total+=(l.get("days_kept")-allowed_days)*0.2
            
        return round(total,2)