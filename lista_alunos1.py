def main():

    listaalunos = []

    b = True

    while b:
        try:
            selecione = int(input("""
            1) Inserir aluno
            2) Exibir todos alunos
            3) Alterar nome do aluno
            4) Excluir todos os alunos 
            5) Excluir aluno pelo número
            6) Sair
            
            Digite: """))

            if selecione < 1 or selecione > 6:
                print("\nDigite de 1 à 6")

            if selecione == 1:
                i = "s"
                while i == "s":
                    nome = input("\nDigite o nome do aluno: ")
                    i = str(input("Deseja inserir mais alunos (s/sim) e (n/não): ")).lower()
                    listaalunos.append(nome)
                    if i == "n":
                        break
                    
            elif selecione == 2:
                if len(listaalunos) == 0:
                    print("\nLista vazia!")
                for n in listaalunos:
                    print(f"nome: {n}")

            elif selecione == 3:
                if len(listaalunos) == 0:
                    print("\nLista vazia!")
                else:
                    i = 0
                    while i < len(listaalunos):
                        print(f"posição: {i} nome: {listaalunos[i]}")
                        i = i + 1
                    posicao = int(input("\nSelecione a posição: "))
                    if posicao > len(listaalunos):
                        print("Posição inválida!")
                        continue
                    novonome = input("Digite o novo nome: ")
                    listaalunos[posicao] = novonome

            elif selecione == 4:
                resposta = input(f"Deseja apagar todos os alunos (s/sim) e (n/não): ").lower()
                if resposta != "s" and resposta != "n":
                    print("Opeção inválida! Escolha s para sim e n para não.")
                else:
                    if resposta == "s":
                        listaalunos.clear()

            elif selecione == 5:
                if len(listaalunos) == 0:
                    print("\nLista vazia!")
                else:
                    i = 0
                    while i < len(listaalunos):
                        print(f"posição: {i} nome: {listaalunos[i]}")
                        i = i + 1 
                    posicao = int(input("\nSelecione a posição: "))
                    if posicao > len(listaalunos):
                        print("Posição inválida!")
                        continue
                    if len(listaalunos) == 0:
                        print("\nLista vazia!")
                    else:
                        a = input("Deseja realmente excluir o aluno ? (s/sim) e (n/não):").lower()
                        if a == "s":
                            listaalunos.pop(posicao)
                      
            elif selecione == 6:
                print("\nprograma encerrado")
                b = False
                    
        except ValueError:
            print("\nDigite um número")

if __name__ == '__main__':
    main()  

    
