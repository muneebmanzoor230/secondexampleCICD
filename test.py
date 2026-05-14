from secnd import yearly_salary, bonus_eligible
def test_yearly_salary():
    assert yearly_salary(10000) == 120000

def test_bonus():
    assert bonus_eligible(60000) == True