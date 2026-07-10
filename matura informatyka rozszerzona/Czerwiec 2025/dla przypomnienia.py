#files
import math

with open("fotowoltaika.txt", "r") as file:
    next(file) #skips to the next line
    one_line_as_string = file.readline()
    all_lines_as_array = file.readlines()
    cleaned_line = one_line_as_string.strip()
    seperated_text = one_line_as_string.strip().split("\t") # \t tabulacja, \n nowa linijka

#divisionq

remainder = 5 % 3
without_remainder = 5 // 3

#sets

set = set()
another_set = {"apple", "tomato", "twoja stara"}
yet_another_set = {"twoja", "twoja stara", "ogórek"}

shared_entries = yet_another_set.intersection(another_set)
subtract_shared_entries = yet_another_set.difference(another_set)
combined_sets = yet_another_set.union(another_set)


# sorting

list_or_array = [1, 5, 7, 1, 4, 7]

sorted_array_min_to_max = list_or_array.copy()
sorted_array_min_to_max.sort()
sorted_array_max_to_min = list_or_array.copy()
sorted_array_max_to_min.sort(reverse=True)
#sorting changes the array and doesn't return anything


def bubble_sort(array: list):
    n = len(array)
    for i in range(n - 1):
        for x in range(n - 1 - i):
            if array[x] > array[x+1]:
                array[x], array[x+1] = array[x+1], array[x]
    return array


secrets = []
with open("tajne.txt", "r") as secret:
    for line in secret:
        secrets.append(line.strip().split())

counter = 0
for secret in secrets:
    number = int(secret[1])
    if number > 1:
        for i in range(2, math.floor(math.sqrt(number) + 1)):
            if number % i == 0:
                counter += 1
                break

print(counter)

largest_number = 0
word = ""
for secret in secrets:
    if int(secret[1]) > largest_number:
        largest_number = int(secret[1])
        word = secret[0]

cezar = ""
for letter in word:
    int_of_number = ord(letter) - 65
    if (int_of_number + 3) > 26:
        int_of_number = (int_of_number + 3) % 26
    else:
        int_of_number += 3
    int_of_number += 65

    cezar = cezar + chr(int_of_number)
print(cezar)
