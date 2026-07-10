i = 0

while i < 1000000:     #jeżeli i jest mniejsze od 1000000 pętla będzie działać
    print(i)           #i
    i = i + 1          #dodaje 1 do i
print("koniec")        #koniec

i = 0                   #i

while True:             #początek pętli można też zacząć od argumentu
    i += 1              #i + 1
    if i % 2 == 1:      #jeżeli reszta z i podzielonego na 2 jest równa 1 przeskakujemy do akcji continue
        continue        #akcja continue wykonuje wszystkie działanie zawarte w pętli od początku (skacze do początku)
    print(i)            #i
    if i >= 10:         #jeżeli i >= 10 akcja break zostanie wykonana
        break           #break zatrzymuje pętle w której sie znajduje
print("koniec")         #koniec