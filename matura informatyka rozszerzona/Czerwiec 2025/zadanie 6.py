from datetime import datetime
import math as math
import time

fotowoltaika_file = open("fotowoltaika.txt", "r")

next(fotowoltaika_file)
fotowoltaika_dane = fotowoltaika_file.readlines()

dane_dzienne = []

for dane_ in fotowoltaika_dane:
    dane = dane_.strip().split("\t")
    dane_dzienne.append(
        {"data": dane[0],
         "wschód": dane[1],
         "zachód": dane[2],
         "stan_zachmurzenia": int(dane[3]),
         "produkcja": float(dane[4].replace(",", ".")),
         "oddanie": float(dane[5].replace(",", ".")),
         "pobranie": float(dane[6].replace(",", "."))}
    )


def zadanie1():
    zużycie = 0
    for dzień in dane_dzienne:
        zużycie += dzień["produkcja"] - dzień["oddanie"] + dzień["pobranie"]

    print(zużycie)
    return zużycie


def zadanie2():
    najdłuższy_ciąg = 0
    pierwszy_dzień_ciągu = ""

    temp_day_holder = ""
    counter = 0
    for i in range(1, len(dane_dzienne)):
        dzień = dane_dzienne[i]
        poprzednie_dane = dane_dzienne[i-1]
        if dzień["stan_zachmurzenia"] <= poprzednie_dane["stan_zachmurzenia"] and dzień["produkcja"] >= poprzednie_dane["produkcja"]:
            if counter == 0:
                temp_day_holder = dzień["data"]
                counter += 1
            else:
                counter += 1
        else:
            if counter > najdłuższy_ciąg:
                najdłuższy_ciąg = counter
                pierwszy_dzień_ciągu = temp_day_holder
            counter = 0
        poprzednie_dane = dane_dzienne[i]

    if counter > najdłuższy_ciąg:
        najdłuższy_ciąg = counter
        pierwszy_dzień_ciągu = temp_day_holder

    print(najdłuższy_ciąg, pierwszy_dzień_ciągu)
    return najdłuższy_ciąg, pierwszy_dzień_ciągu


def time_to_integer(time):
    hours, minutes, seconds = time.split(":")
    hours = int(hours) * 60 * 60
    minutes = int(minutes) * 60
    return int(seconds) + minutes + hours

def zadanie3():
    suma_wszystiego = {}  #{czas_słońce: {produkcja: [], oddanie: [], pobranie: []}}
    for i in range(len(dane_dzienne)):
        data = dane_dzienne[i]
        czas_słońce = (time_to_integer(data["zachód"]) - time_to_integer(data["wschód"]))
        czas_słońce = math.floor(czas_słońce // (60 * 60))

        if czas_słońce in suma_wszystiego.keys():
            suma_wszystiego[czas_słońce]["produkcja"].append(data["produkcja"])
            suma_wszystiego[czas_słońce]["pobranie"].append(data["pobranie"])
            suma_wszystiego[czas_słońce]["oddanie"].append(data["oddanie"])
        else:
            suma_wszystiego[czas_słońce] = {
                "produkcja": [data["produkcja"]],
                "pobranie": [data["pobranie"]],
                "oddanie": [data["oddanie"]]
            }
    print(suma_wszystiego)


    for czas_słońce_key in suma_wszystiego.keys():
        czas_słońce = suma_wszystiego[czas_słońce_key]
        suma_produkcja = 0
        średnia_produkcja = 0
        for produkcja in czas_słońce["produkcja"]:
            suma_produkcja += produkcja
        średnia_produkcja = round(suma_produkcja / len(czas_słońce["produkcja"]), 3)

        suma_pobranie = 0
        średnia_pobranie = 0
        for pobranie in czas_słońce["pobranie"]:
            suma_pobranie += pobranie
        średnia_pobranie = round(suma_pobranie / len(czas_słońce["pobranie"]), 3)

        suma_oddanie = 0
        średnia_oddanie = 0
        for oddanie in czas_słońce["oddanie"]:
            suma_oddanie += oddanie
        średnia_oddanie = round(suma_oddanie / len(czas_słońce["oddanie"]), 3)

        print(f"nasłonecznienie: {czas_słońce_key}  Średnia produkcja: {średnia_produkcja}  Średnie oddanie: {średnia_oddanie}  Średnie pobranie: {średnia_pobranie}")


def zadanie4():
    portfel = 100
    ile_dni_poniżej_50 = 0
    ile_portfel_każdego_dnia = set()

    for i in range(len(dane_dzienne)):
        dzień = dane_dzienne[i]
        print(dzień["data"])
        portfel += dzień["oddanie"] * 0.8
        portfel -= dzień["pobranie"]
        portfel = round(portfel, 3)
        if portfel < 50:
            ile_dni_poniżej_50 += 1
        ile_portfel_każdego_dnia.add(portfel)

    print(portfel, ile_dni_poniżej_50, math.ceil(100 - min(ile_portfel_każdego_dnia)))

zadanie4()