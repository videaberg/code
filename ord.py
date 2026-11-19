listan = []
for i in range(5):
    orden = input(f'skriv ord {i + 1}: ')
    listan.append(orden)
listan.sort()
print('Jag sorterade dina ord, ', listan)
listan.reverse()
print('Nu är det bokstavsordnat fast i reverse, ', listan)