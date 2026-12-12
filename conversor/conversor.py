#aqui recebemos celsius e transformamos para Farenheit
def C_paraF(C):
    F = (C*9/5) +32
    return F
#aqui recebemos Farenheit para celsius
def F_paraC(F):
    C = (F-32)*5/9
    return C
def menu():
    while True:
        op = int(input('1. Celsius para Farenheit: \n' + '2. Farenheit para Celsius: '))
        
        if op ==1:
            C=int( input('Graus Celsius: '))
            print('Convertido: ', C_paraF(C),' graus Farenheit\n')
        elif op ==2:
            F=int( input('Graus Farenheit: '))
            print('Convertido: ', F_paraC(F), 'graus celsius\n')
        else:
            print('Opção invalida')            
menu()