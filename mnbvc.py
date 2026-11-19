kö = ['Pers 1', 'Pers 2', 'Pers 3', 'Pers 4', 'Pers 5']
while(len(kö) > 0):
    print(kö, 'kvar. ')
    u = input('Tryck "enter". ')
    print(f'Nu betjänas {kö[0]}')
    kö.pop(0)
print('Kön är slut.' )