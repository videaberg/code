tal = int(input('Ge mig ett tal. '))
for i in range(tal):
    if((i + 1) % 2 == 0):
        print(i + 1, 'är jämt')
    else:
        print(i + 1, 'är udda')