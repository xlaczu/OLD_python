

def C_to_F(stopnie_celcjus: int):
    stopnie_F = int(stopnie_celcjus) * 1.8 + 34
    print("podanie stopnie w celcjuszach: " + str(stopnie_celcjus) + "  te same stopnie w farrenhaicie: " + str(stopnie_F))
    return stopnie_F

C_to_F(123)


def isEven(liczba: int):
    result = float.is_integer(liczba / 2)
    if result:
        print("liczba " + str(liczba) + " jest parzysta")
    else:
        print("liczba " + str(liczba) + " jest nie parzysta")

    return result

isEven(52141)


def get_initials(name: str):
    firsInitial = name[0]

    spaceIndex = name.find(" ")
    if spaceIndex != -1:
        secondInitial = name[spaceIndex + 1]

    print("name: " + name + " initials: " + firsInitial + secondInitial)
    return firsInitial + secondInitial

get_initials("Jakub Łączek")


def checkTriangle(L1: int, L2: int, L3: int):
    sidesList = [L1, L2, L3]
    sidesList.sort(reverse=True)

    succes = sidesList[0] < sidesList[1] + sidesList[2]
    
    if succes:
        print(f"sides: {L1}, {L2}, {L3}  can make a triangle")
    else:
        print(f"sides: {L1}, {L2}, {L3}  can not make a triangle")
    return succes


print(str(checkTriangle(5, 6, 10)))


def reverse(string: str):
    n = len(string)
    reversedString: str = ""

    for i in range(n):
        letter = string[n - i - 1]
        reversedString = reversedString + letter
    
    print(f"input = '{string}'    reversed = '{reversedString}'")
    return reversedString

reverse("testowanko jazda z kurwami")


def prize(days: int):
    sum = 0

    for i in range(days):
        sum += i + 1
    
    print(f"number of days: {str(days)}, final prize money = {sum}")
    return sum

prize(10)


def countChars(text: str):
    finalDict = {}

    text = text.upper()

    for i in range(len(text)):
        currentAperances = finalDict.get(text[i], None)
        if currentAperances == None:
            finalDict[text[i]] = 1
        else:
            finalDict[text[i]] = currentAperances + 1
    
    print(f"submited text: '{text}',  output dictionary: {finalDict}")
    return finalDict

countChars("TeStowanko jazda z kurwami")


def normalize(array: list):
    tempSortedArray = array.copy()
    tempSortedArray.sort(reverse=True)

    minValue = tempSortedArray[len(tempSortedArray) - 1]
    maxValue = tempSortedArray[0]
    valuesDiferemce = maxValue - minValue

    finalArray = []
    for i in array:
        finalArray.append((i - minValue) / valuesDiferemce)

    print(f"starting array: {array}")
    print(f"result array:  {finalArray}")
    return finalArray

normalize([2, 19, 45, 8, 66, 12, 18])


def sumUp(scores: list):
    finalScores = []
    
    for i in range(0, len(scores), 5):
        individualScores = scores[i:i+5]
        finalIndividualScore = sum(individualScores) - min(individualScores) - max(individualScores)

        finalScores.extend(individualScores)
        finalScores.append(finalIndividualScore)

    print(scores)
    print(finalScores)
    return finalScores

sumUp([4, 5, 5, 6, 5, 4, 5, 4, 5, 5, 3, 3, 5, 2, 4])


def first_letters(Countries1: list, Countries2: list):
    sharedLetters = []
    
    for country1 in Countries1:
        firstLetter = country1[0]
        for country2 in Countries2:
            if not (firstLetter in sharedLetters) and country2[0] == firstLetter:
                sharedLetters.append(firstLetter)
    
    print(Countries1, Countries2)
    print(sharedLetters)

    return sharedLetters

first_letters(['San Marino', 'Georgia', 'United Arab Emirates', 'Canada', 'Poland'], ['Ghana', 'Saudi Arabia', 'Bosnia and Herzegovina', 'Peru'])


def zadanko11():
    print(17 * 23)

zadanko11()


def formatName(variable: str):
    print(variable)

    while True:
        curr_index = variable.find("_")
        if curr_index == -1:
            break
        else:
            variable = variable[0:curr_index] + variable[curr_index+1:len(variable)].capitalize()
    
    print(variable)
    return variable

formatName("cammel_case_test")


def zadanko13():
    ct = 1
    while ct <= 10:
        print(ct)
        ct += 1

zadanko13()