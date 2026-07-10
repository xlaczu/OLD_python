from xxlimited_35 import Null

ciąg_plik = open("dane.txt", "r")

ciąg = ciąg_plik.readline()
ciąg_plik.close()

wyniki_plik1 = open("wyniki3_1.txt", "w")
wyniki_plik2 = open("wyniki3_2.txt", "w")
wyniki_plik3 = open("wyniki3_3.txt", "w")
wyniki_plik4 = open("wyniki3_4.txt", "w")

cyfry = {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}

numbers_int = []

def extract_numbers():
    liczba = ""
    writing_number = False
    for i in ciąg:
        if cyfry.intersection(i):
            writing_number = True
            liczba = liczba + i
        elif writing_number == True:
            writing_number = False
            numbers_int.append(liczba)
            liczba = ""

extract_numbers()

def zadanie1():
    licznik = 0
    for liczba in numbers_int:
        if str(liczba)[0:2] == "50":
            licznik += 1

    print(licznik)
    return licznik

def zadanie2():
    dziennik_wystąpień = {}
    for liczba in numbers_int:
        for cyfra in str(liczba):
            if cyfra in dziennik_wystąpień.keys():
                dziennik_wystąpień[cyfra] = dziennik_wystąpień[cyfra] + 1
            else:
                dziennik_wystąpień[cyfra] = 1

    max_ = max(dziennik_wystąpień.values())
    for key in dziennik_wystąpień.keys():
        if dziennik_wystąpień[key] == max_:
            print(key, max_)
            return key, max_


def zadanie3():
    matching_phone_numbers = []
    for number in numbers_int:
        if len(str(number)) == 9 and str(number)[0] == "5":
            matching_phone_numbers.append(str(number))

    print(matching_phone_numbers)
    return matching_phone_numbers


def zadanie4():
    phone_numbers = []
    for number in numbers_int:
        if len(str(number)) == 9:
            phone_numbers.append(number)

    phone_number_and_lenght = {}

    for phone_number in phone_numbers:
        digits_set = set()
        for digit in str(phone_number):
            digits_set.add(digit)

        phone_number_and_lenght[phone_number] = len(digits_set)

    result = []

    min_ = min(phone_number_and_lenght.values())
    for key in phone_number_and_lenght.keys():
        if phone_number_and_lenght[key] == min_:
            result.append(str(key))

    print(result)
    return result


wyniki_plik1.write(str(zadanie1()))
wyniki_plik1.close()

wyniki_plik2.write(str(zadanie2()))
wyniki_plik2.close()

out = zadanie3()
for i in out:
    wyniki_plik3.writelines(i + "\n")
wyniki_plik3.close()

out = zadanie4()
for i in out:
    wyniki_plik4.write(i + "\n")
wyniki_plik4.close()