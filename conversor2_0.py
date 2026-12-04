def K_paraC(K):
    C = K - 273.15
    return C

def C_paraK(C):
    K = C + 273.15
    return K

def C_paraF(C):
    F = (C*9/5) +32
    return F

def F_paraC(F):
    C = (F-32)*5/9
    return C

def menu():
    while True:
        print("===== CONVERSOR DE TEMPERATURA =====")
        print("1 - Kelvin para Celsius")
        print("2 - Celsius para Kelvin")
        print("3 - Celsius para Fahrenheit")
        print("4 - Fahrenheit para Celsius")
        
        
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
        elif op==4:
            F=float(input("Graus Fahrenheit: "))
            print("Convertido: ", F_paraC(F), "graus Celsius\n")
        else:
            print("Opção invalida!")

menu()