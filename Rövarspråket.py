lsta = ['B','b','C','c','D','d','F','f','G','g','H','h','J','j','K','k','L','l','M','m','N','n','P','p','q','R','r','S','s','T','t','V','v','W','w','X','x','Z','z']
def Rövarspråket(x):
    L = ''
    for i in x:
        if(i in lsta):
            L += i + 'o' + i
        else:
            L += i
    print(L)

def svenska(y):
    l = ''
    i = 0
    while(i < len(y)):
        if(y[i] in lsta):
            l += y[i]
            i += 3
        else:
            l += y[i]
            i += 1
    print(l)

# anrop
K = True
while(K == True):
    h = input('Vad vill du göra? A = Sv - Rö, B = Rö - Sv, C = Stäng programmet. ')
    if(h == 'A' or h == 'a'):
        svenska(input('Skriv en mening så kommer jag att översätta det till svenska. '))
    elif(h == 'B' or h == 'b'):
        Rövarspråket(input('Skriv en mening så kommer jag att översätta det till rövarspråk. '))
    elif(h == 'C' or h == 'c'):
        print('Programmet har slutat')
        K = False
    else:
        print('Du skrev inte något jag vet om. ')