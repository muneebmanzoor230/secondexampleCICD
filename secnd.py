def yearly_salary(monthly_salary):
    return monthly_salary * 12


def bonus_eligible(salary):
    if salary >= 50000:
        return True
    else:
        return False

print(yearly_salary(10000))