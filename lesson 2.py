print("kolejność:")   #kolejność:

print((2+2)*2)

print("dzielenie:")   #dzielenie:

print(5/2)   #dzielenie z liczbami po przecinku
print(5//2)  #dzielenie bez liczb po przecinku

print("mnożenie:")   #mnożenie

print(5*5)   #mnożenie
print(5**5)  #potengowanie

print("skrócone operatoty:")   #skrócone operatory

x=5
print(x)
x=x+1     #dodawanie 1 do x
print(x)
x+=1      #dodawanie 1 do x
print(x)

#ctrl+d = duplikacja linijki    ctrl+shiift+(strzałka) = przenoszenie linijki

print("konwersja:")

a=input("podaj 1 liczbe: ")                  #zapisze sie w formie tekstu
print(a)
b=input("podaj 2 liczbe: ")                  #zapisze sie w formie tekstu
print(b)
print('A + B =')
print(a+b)                                   #zostanie dodany do siebie tekst samiast cyfr
print('Liczba A + Liczba B =')
print(int(a)+int(b))                         #(int) ustawia zmienne na cyfry całkowite więc (print) utworzy działanie
aa=input("podaj liczbe po przecinku: ")                 #aa = liczba po przecinku
aaa=a+"."+aa                                            #ustala zmienną "aaa" która zawiera w sabie "a" i "aa"
print(aaa)                                              #wyświetla liczbę (a+aa) (liczba całkowita + liczba niecałkowita)
bb=input("podaj liczbe po przecinku: ")                 #bb = liczba po przecinku
bbb=b+"."+bb                                            #ustala zmienną "aaa" która zawiera w sabie "b" i "bb"
print(bbb)                                              #wyświetla liczbę (b+bb) (liczba całkowita + liczba niecałkowita)
print('Liczba A + Liczba B = ')
print(float(aaa)+float(bbb))                            #jeżeli liczby posiadają cyfry po przecinku używamy (float)
print("--------------------------------------------------------------------------------")
x=2                                          #zapisane jako cyfra nie text
y=2                                          #zapisane jako cyfra nie text
print(x+y)                                   #zwykłe ruwnanie matematyczne
print(str(x)+str(y))                         #konwersacja cyfr na text za pomocą (str) i dodanie do siebie
del y                                        #usuwa "y"
del x                                        #usuwa "x"