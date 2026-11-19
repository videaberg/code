påsen = []
tru = True
while(tru):
    skriv = input('V: Visa påsens innehåll. S: Spara i påsen. F: Leta efter något. K: Radera något som du har lagt in. H: Sortera listan. Q: Avsluta programmet. ')
    if(skriv == 'V'):
        print(påsen)
    elif(skriv == 'S'):
        läggin = input('Spara något i påsen. ')
        if(läggin not in påsen):
            påsen.append(läggin)
            print(läggin, 'har sparats i påsen. ')
        elif(läggin in påsen):
            print(läggin, 'är redan i påsen. ')
    elif(skriv == 'F'):
        leta = input('Vad letar du efter? ')
        if(leta in påsen):
            print(leta, 'är i påsen. ')
        else:
            print(leta, 'är inte i påsen. ')
    elif(skriv == 'K'):
        print(påsen)
        radera = input('Vad vill du radera? ')
        if(radera in påsen):
            confirmera = input('Vill du verkligen radera det här? Svara ja eller nej. ')
            if(confirmera == 'ja' or 'Ja'):
                påsen.remove(radera)
                print('Det är raderat. ')
            if(confirmera == 'nej' or 'Nej'):
                print('Ok. ')
        else:
            print('Det är inte i påsen. ')
    elif(skriv == 'H'):
        påsen.sort()
        print('Påsen är sorterad. ')
    elif(skriv == 'Q'):
        print('Avslutar programmet. ')
        tru = False
    else:
        print(skriv, 'betyder inget för det här programmet. ')