fila = []

while True:
    
    print("\n====== Menu de Escolhas ======")
    print(f"\n1 - Para adicionar o item a fila\n")
    print(f"2 - Para remover o item da fila\n")
    print(f"3 - para ver a fila\n")
    print(f"4 - Para sair do programa\n")

    try:
        opcao = int(input("Digite a opção desejada: "))
    except ValueError:
        print("Digite apenas números")
        continue

    if opcao == 1:
        item = input("Digite o item para ser adicionado a fila: ")
        fila.append(item)
        print(f"{item} adicionado a fila")
        
        print("\nDeseja dar prioridade(S/N)?")
        prioridade = input().upper()
        if prioridade == "S":
            if len(fila) == 0:
                print("Nenhum item na fila para dar prioridade")
                continue
            item_prioridade = input("Digite o item para ser adicionado a fila com prioridade: ")
            fila.insert(0, item_prioridade)
            print(f"{item_prioridade} adicionado a fila com prioridade")
        
    if opcao == 2:
        if len(fila) == 0:
            print("Nenhum item na fila para ser removido")
            continue
        removido = fila.pop(0)
        print(f"{removido} removido da fila")
        
    if opcao == 3:
        print(f"Fila: {fila}")
        
    if opcao == 4:
        print("Saindo do programa")
        break
    
    
