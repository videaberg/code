ord = input('Ge mig något ord. ')
lista = []
felgissningar = 0
maxgissningar = 6
lifeline = [
r"""
 ♥ ♥ ♥ ♥ ♥ ♥
      O
     /|\
     / \
""",
r"""
 ♥ ♥ ♥ ♥ ♥
      O
     /|\
     / \
""",
r"""
 ♥ ♥ ♥ ♥
      O
     /|\
     / \
""",
r"""
 ♥ ♥ ♥
      O
     /|\
     / \
""",
r"""
 ♥ ♥
      O
     /|\
     / \
""",
r"""
 ♥
      O
     /|\
     / \
""",
r"""
      
      O
     /|\
     / \
"""
]
while(felgissningar < maxgissningar):
    display = ' '
    for bokstav in ord:
        if(bokstav in lista):
            display += bokstav + ' '
        else:
            display += "_ "
    print(lifeline[felgissningar])
    print('ord ' + display)

    if("_" not in display):
        print('Du vann! Ordet var ' + ord + '.')
    print(lista)

    gissningen = input('Vad är gissningen? ')

    if(len(gissningen) != 1):
        print('Du ska bara skriva "EN" ""BOKSTAV""! ')
        continue

    if(gissningen in lista):
        print('Du har redan gissat på detta. ')
        continue

    (lista.append(gissningen))

    if(gissningen in ord):
        print('Gissningen var korrekt. ')
    else:
        felgissningar += 1
        print('Gissningen var fel. ')
else:
    print(lifeline[6])
    print('GAME OVER! ')
    print('Ordet var ' + ord + '.')