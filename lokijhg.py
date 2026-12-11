def största_talet(a,b,c):
    if(a>b and a>c):
        print(f'{a} is the biggest number. ')
    elif(b>a and b>c):
        print(f'{b} is the biggest number. ')
    elif(c>a and c>b):
        print(f'{c} is the biggest number. ')

# anrop
x = största_talet(int(input('Skriv ett nummer. ')), int(input('Skriv ett nummer. ')), int(input('Skriv ett nummer. ')))
print(x)