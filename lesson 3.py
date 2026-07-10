x = True
y = False
print(x, y)

print(5 == 5)  # zostanie wydrókowany "True" ponieważ działanie jest poprawne ("==" oznacza "równa sie")
print(5 == 1)  # zostanie wydrókowany "False" ponieważ działanie jest niepoprawne
print(5 != 6)  # "!=" oznacza "nie równa sie" i działa na takiej samej zasadzie jak równa sie
print(5 < 6)  # działa na takiej samej zasadzie jak pozostałe i oznacza "czy 5 jest mniejsza niż 6"
print(5 > 6)  # działa na takiej samej zasadzie jak pozostałe i oznacza "czy 5 jest większa niż 6"
print(5 <= 6)  # działą na takiej samej zasadzie jak pozostałe i oznacza "czy 5 jest mniejsze lub równe od 6"
print(5 >= 6)  # działa na takiej samej zasadzie jak pozostałe i oznacza "czy 5 jes większe lub równe od 6"

print("instrukcja warunkowe 'if'")

if 5 == 5:  # jeżeli 5=5
    print("prawda")
if False:  # jeżeli ? jest prawdą
    print(fałsz)
if True:  # jeżeli ? jest fałszem
    print("prawda")

print('---------')

x=input("wpisz 1 liczbe: ")
y=input("wpisz 2 liczbe: ")

if x>y:
    print("mniejsze")
elif x<y:
    print("większe")
elif x==y:
    print("równe")
else:
    print("równe")