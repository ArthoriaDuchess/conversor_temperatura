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

def C_paraN(C):
    N = C * 0.33
    return N

def N_paraC(N):
    C = N * (100 / 33)
    return C

def D_paraN(D):
    return 33 - D * 0.22

def D_paraC(D):
    return 100 - (D * 2 / 3)

def C_paraRe(C):
    R = C * 0.8
    return R

def Re_paraC(Re):
    C = Re * 1.25
    return C

def C_paraRa(C):
    Ra = (C * 9 / 5) + 491.67
    return Ra

def Ra_paraC(Ra):
    C = (Ra - 491.67) * 5 / 9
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
        print("9 - Celsius para Newton")
        print("10 - Newton para Celsius")
        print("11 - Delisle para Newton")
        print("12 - Delisle para Celsius")
        print("13 - Celsius para Réaumur")
        print("14 - Réaumur para Celsius")
        print("15 - Celsius para Rankine")
        print("16 - Rankine para Celsius")
        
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
        if op== 6:
            K = float(input("Graus Kelvin: "))
            print("Convertido: ", K_paraF(K), "graus Fahrenheit\n")
        if op== 7:
            C = float(input("Graus Celsius: "))
            print("Convertido: ", C_paraR(C), "graus RØmer\n")
        if op== 8:
            R = float(input("Graus RØmer: "))
            print("Convertido: ", R_paraC(R), "graus Celsius")
        if op== 9:
            C = float(input("Graus Celsius: "))
            print("Convertido: ", C_paraN(C), "graus Newton")
        if op== 10:
            N = float(input("Graus Newton: "))
            print("Convertido: ", N_paraC(N), "graus Celsius") 
        if op== 11:
            D = float(input("Graus Delisle: "))  
            print("Convertido: ", D_paraN(D), "graus Newton") 
        if op== 12:
            D = float(input("Graus Delisle: "))
            print("Convertido: ",D_paraC(D), "graus Celsius")
        if op== 13:
            C = float(input("Graus Celsius: "))
            print("Convertido: ", C_paraRe(C), "graus Réaumur")
        if op== 14:
            Re = float(input("Graus Réaumur: "))
            print("Convertido: ", Re_paraC(Re), "graus Celsius")
        if op== 15:
            C = float(input("Graus Celsius: "))
            print("Convertido: ", C_paraRa(C), "graus Rankine")
        if op== 16:
            Ra = float(input("Graus Rankine: "))
            print("Convertido: ", Ra_paraC(Ra), "graus Celsius")
                      
        else:
            print("Opção invalida!")
            
menu()