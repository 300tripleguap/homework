from bill import split_bill

def main():
    try:
        people = int(input("Сколько участников: "))
        total = int(input('Итоговая сумма: '))
    except ValueError as error:
        print(error)
        return

    result = split_bill(total, people)   
    print(result)
    print('hi')



if __name__ == "__main__":
    main()
#main()