import datetime as dt


def age_calculator(date):
    date = dt.datetime.strptime(date, "%d-%m-%Y")
    today = dt.datetime.today()
    age = today.year - date.year - \
        ((today.month, today.day) < (date.month, date.day))
    return age


print(age_calculator("01-01-1990"))
print(age_calculator("06-12-1972"))
