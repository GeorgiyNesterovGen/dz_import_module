
from application.db.people import get_employees
from application.salary import calculate_salary
import datetime

if __name__ == "__main__":
    
    date = datetime.datetime.now()
    print(date)
    get_employees()
    calculate_salary()