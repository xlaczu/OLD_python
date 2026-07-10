import os
import sys
from os import system


cls = lambda: system("cls")


haslo = input("haslo: ")
cls()
haslo_liczba_liter = (len(haslo))
print("\rhaslo: " + "*" * haslo_liczba_liter)
print(haslo_liczba_liter)


print("------\n"
      "\\\\   \\\\\n"
      " \\\\   \\\\\n"
      "  \\\\   \\\\\n"
      "   \\\\   \\\\\n"
      "    \\\\   \\\\\n"
      "     ------\n")