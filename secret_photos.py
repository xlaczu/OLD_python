import time
import sys
import os


def delete_last_line():
    sys.stdout.write("\r ")


def przerwa():
    print()
    print()


def animacja():
    animation_countdown = 0
    while animation_countdown < 5:
        sys.stdout.write("\rloading: -")
        time.sleep(0.3)
        sys.stdout.write("\rloading: \\")
        time.sleep(0.3)
        sys.stdout.write("\rloading: |")
        time.sleep(0.3)
        sys.stdout.write("\rloading: /")
        time.sleep(0.3)
        animation_countdown += 1


zlo_totalne = "C:\\Users\\kubat\\AppData\\Roaming\\Python\\Python39\\Scripts\\zlo_totalne"
foldery = 0
zlo_totalne_a = 0
x = 0
y = 0
logged = 0


print("###########################################")
print("################## HELLO ##################")
print("###########################################")
przerwa()
przerwa()
time.sleep(1)

animacja()

sys.stdout.write("\r ")
time.sleep(0.5)
sys.stdout.write("\rto exit type 'stdown' in any moment")
przerwa()
time.sleep(1)

while x == 0:
    login = input("login:")     # TODO: zrobić zabezpieczenie przed wyświetlaniem loginu i hasła
    print()
    if login == "stdown":
        break
    elif login == "laczekjakub":
        while y == 0:
            print()
            haslo = input("hasło:")
            print()
            if haslo == "stdown":
                break
            elif haslo == "23112006":
                x = 1
                y = 1
                logged = 1
                break
            else:
                print()
                print("złe hasło")
                print()
        break
    else:
        print()
        print("zły login")
        print()

while logged == 1:
    przerwa()
    przerwa()
    print("zalogowany")
    przerwa()
    animacja()
    sys.stdout.write("\r" + "______________________________" * 10)
    przerwa()
    time.sleep(0.5)
    while foldery == 0:
        print()
        print("foldery:")
        print()
        print("-zlo_totalne")
        przerwa()
        folder = input("wybierz folder:")
        print()
        print("______________________________" * 10)
        if folder == "stdown":
            logged = 0
            break
        elif folder == "zlo_totalne":
            while zlo_totalne_a == 0:
                files = str(os.listdir(zlo_totalne))
                files_split = files.split(",")
                files_ilosc = (len(files_split))
                files_display_count = 0
                print()
                print("aby wrócic wpisz 'powrot'")
                print()
                print("______________________________" * 10)
                while files_display_count < files_ilosc:
                    print(files_split[files_display_count])
                    files_display_count += 1
                przerwa()
                plik = input("wybierz plik:")
                print()
                print("______________________________" * 10)
                if plik == "powrot":
                    break
                elif plik == "stdown":
                    logged = 0
                    foldery = 1
                    zlo_totalne_a = 1
                    break
                else:
                    zdjecie = zlo_totalne + "\\" + plik
                    os.startfile(zdjecie)
        else:
            print()
            print("zły folder")     # TODO: dodać ostrzeżenia/zabezpieczenie przed wybraniem złego pliku
            print()

przerwa()
przerwa()
przerwa()
print("###########################################")
print("################# GOODBYE #################")
print("###########################################")
# TODO: dodać oprawe graficzną
# TODO: po skończeniu exportować w plik jako aplikacje