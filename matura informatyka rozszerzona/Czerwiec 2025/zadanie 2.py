def długość(x):
    ilość_cyfr = 0
    temp_x = x
    while temp_x > 0:
        ilość_cyfr += 1
        temp_x = temp_x // 10

    return ilość_cyfr


def potęga(liczba, potęga_):
    mnożnik = liczba
    while potęga_ > 1:
        liczba = liczba * mnożnik
        potęga_ = potęga_ - 1
    return liczba


def cięcie(x):
    lenght = długość(x)
    half = lenght / 2
    dzielnik = potęga(10, half)

    a = x // dzielnik
    b = x % dzielnik
    return a, b


def czy_PWP(a, b):
    dzielniki_a = set()
    dzielniki_b = set()

    for i in range(1, a):
        if a % i == 0:
            dzielniki_a.add(i)

    for i in range(1, b):
        if b % i == 0:
            dzielniki_b.add(i)

    if len(dzielniki_a.intersection(dzielniki_b)) == 1:
        return True
    else:
        return False

with open("liczby1.txt", "r") as file:
    print(next(file))

    ilośc_liczb_PWP = 0

    for f in file:
        x = int(f)
        a, b = cięcie(x)
        if czy_PWP(a, b) == True:
            ilośc_liczb_PWP += 1
    print(ilośc_liczb_PWP)