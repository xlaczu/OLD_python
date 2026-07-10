print("film od 18 lat")
print("koszt biletu: 40zl")

x=input("wiek: ")
y=input("ilość pieniędzy: ")
z=input("male or female: ")


if int(y)>=40:
    if str(z)=="male":
        if int(x)<18:
            print("masz za mało lat")
    elif str(z)=="female":
        if int(x)>=16:
            if int(x)>=18:
                print("możesz wejść")
            else:
                print("możesz wejść jeżeli pokażesz że jesteś wystarczająco dorosła i mi obciągniesz")
        else:
            print("masz za mało lat")
    else:
        print("kosmitów nie wpuszczamy")
elif int(y)>=30:
    if str(z)=="male":
        if int(x)>=18:
            print("możesz obejżeć film ale potym musisz zmywać")
        else:
            print("nie stać cię i masz za mało lat")
    elif str(z)=="female":
        if int(x)>=18:
            print("nie stać cię")
        elif int(x)>=16:
            print("jeżeli mi obciągniesz zignoruje fakt że masz za mało pieniędzy i jesteś za młoda")
        else:
            print("nie stać cie i jesteś za młoda")
    else:
        print("kosmitów nie wpuszczamy")
elif int(y)<30:
    if str(z)=="female":
        if int(x)>=16:
            if int(x)<=19:
                print("nie stać cie ale jeżeli mi obciągniesz to cie wpuszcze")
            else:
                print("nie stać cie")
        else:
            print("nie stać cie i masz za mało lat")
    elif str(z)=="male":
        if int(x)>=18:
            print("nie stać cie")
        else:
            print("nie stać cię i masz za mało lat")
    else:
        print("kosmitów nie wpuszczamy")

