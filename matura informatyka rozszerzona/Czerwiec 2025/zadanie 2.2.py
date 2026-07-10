liczby2_plik = open("liczby2.txt", "r")
odpowiedź_plik = open("wyniki2_3.txt", "w")

liczby2 = liczby2_plik.readlines()

liczby2_plik.close()

największy_stopień_kaprekara = 0
liczba_z_najwiekszym_stopniem = 0

for liczba in liczby2:
    stopień_kaprekara = 0
    potęga_liczby = str(int(liczba) * int(liczba))

    for i in range(1, len(potęga_liczby)):
        a = int(potęga_liczby[0:i])
        b = int(potęga_liczby[i:len(potęga_liczby)])
        if a + b <= int(liczba):
            stopień_kaprekara += 1

    if stopień_kaprekara > największy_stopień_kaprekara:
        największy_stopień_kaprekara = stopień_kaprekara
        liczba_z_najwiekszym_stopniem = int(liczba)

print(największy_stopień_kaprekara)
print(liczba_z_najwiekszym_stopniem)

odpowiedź_plik.write("największy stopień kaprekara = " + str(największy_stopień_kaprekara) + "\n")
odpowiedź_plik.write("liczba posiadające ten stopień to = " + str(liczba_z_najwiekszym_stopniem))
odpowiedź_plik.close()