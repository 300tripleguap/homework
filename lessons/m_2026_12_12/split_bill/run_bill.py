#from bill import split_bill

#from bill import (
#    split_bill,
#    sum 
#)

from bill import *
"""
Это тоже самое что прописать в файле 
#import run_bill
def split_bill(total, people):
    print(__name__)

    if people <= 0:
        raise ValueError("Участников должно быть больше нуля")
    return total / people
print(__name__)
if __name__ == "__main__":
    print('Hello, World!')
"""

#import run_bill

def main():
    try:
        people = int(input("Сколько участников: "))
        total = int(input('Итоговая сумма: '))
    except ValueError as error:
        print(error)
        return

    result = split_bill(total, people)   
    # result = bill.split_bill(total, people)
    print(result)
    print('hi')

sum_new()
sum()


if __name__ == "__main__":
    main()
#main()