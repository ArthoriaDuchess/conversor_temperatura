def K_paraC(K):
    C = K - 273.15
    return C

def C_paraK(C):
    K = C + 273.15
    return K

def C_paraF(C):
    F = (C * 9/5) +32
    return F

def F_paraC(F):
    C = (F - 32)*5/9
    return C

def F_paraK(F):
    K = (F - 32)*5/9 + 273.15
    return K

def K_paraF(K):
    F = (K - 273.15)*9/5 + 32
    return F

def C_paraR(C):
    R = (C * 21 / 40) + 7.5
    return R

def R_paraC(R):
    C = (R - 7.5) * 40 / 21
    return C

def menu():
    while True:
        print("===== CONVERSOR DE TEMPERATURA =====")
        print("1 - Kelvin para Celsius")
        print("2 - Celsius para Kelvin")
        print("3 - Celsius para Fahrenheit")
        print("4 - Fahrenheit para Celsius")
        print("5 - Fahrenheit para Kelvin")
        print("6 - Kelvin para Fahrenheit")
        print("7 - Celsius para RØme")
        print("8 - RØmer para Celsius")
        
        op = int(input("Selecione uma opção: "))
        
        if op ==1:
            K=float(input("Graus Kelvin: "))
            print("Convertido: ", K_paraC(K), "graus Celsius\n")
        if op==2:
            C=float(input("Graus Celsius: "))
            print("Convertido: ", C_paraK(C), "graus Kelvin\n")
        if op==3:
            C=float(input("Graus Celsius: "))
            print("Convertido: ", C_paraF(C), "graus Fahrenheit\n")
        if op==4:
            F=float(input("Graus Fahrenheit: "))
            print("Convertido: ", F_paraC(F), "graus Celsius\n")
        if op==5:
            F=float(input("Graus Fahrenheit: "))
            print("Convertido: ", F_paraK(F), "graus Kelvin\n")
        if op == 6:
            K = float(input("Graus Kelvin: "))
            print("Convertido: ", K_paraF(K), "graus Fahrenheit\n")
        if op == 7:
            C = float(input("Graus Celsius: "))
            print("Convertido: ", C_paraR(C), "graus RØmer\n")
        if op== 8:
            R = float(input("Graus RØmer: "))
            print("Convertido: ", R_paraC(R), "graus Celsius")
                      
        else:
            print("Opção invalida!")
            
menu()