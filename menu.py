# DEIXANDO O CODIGO MAIS PROFISSIONAL

#função para verificar pin
def verif_senha(PIN):
    return PIN == 123456

#funcao para verificar o login e senha
def verif_login(usuario, senha):
    return usuario == "Coutinho" and senha == 212121

#Funcao para o menu
def funcao_menu():
    print("""
    ----- MENU -----

    1- Ver Saldo
    2- Depositar
    3- Sacar
    4- Sair
    """)

#apenas o inicio
print("""
    PARA ACESSAR SUA CONTA FAÇA O LOGIN
      """)

#variaveis para fazer o while e apresentar o menu
tentativas = 3
logado = False
saldo = 5000

# while para fazer repeticao do login e senha.
# Se login for efetuado abrir o menu
# Se o login n for efetuado fechar programa
while tentativas > 0:
    usuario = input("Digite o usuário: ")
    senha = int(input("Digite a senha: "))

    acesso = verif_login(usuario, senha)

    if acesso:
        print("Acesso Liberado")
        logado = True
        break

    else:
        tentativas -= 1
        print("Usuario ou senha Invalidos!")
        print(f"Tentativas restantes {tentativas}")

    if tentativas == 0:
     print("Acesso Bloqueado!")

# Se o login for efetuado mostrar menu
# while para fazer o laco de repeticao do menu
if logado == True:
    opcao = 0
    while opcao != 4:
        funcao_menu()
        opcao = int(input("ESCOLHA A OPCAO DESEJADA: "))
        
        if opcao == 1:
            print("""
     ---VER SALDO---

                    """)
            print(f"Seu saldo é: R$ {saldo}")
        
        elif opcao == 2:
           
            tentativas = 3
            while tentativas > 0:
                
                sen = int(input("DIGITE O PIN: "))
                
                if verif_senha(sen):
                    print("""
      ---DEPOSITO---

                            """)
                    deposito = int(input("Digite o Valor que deseja depositar: "))
                    
                    if deposito <= 0:
                        print("Erro!")
                    
                    else:
                        saldo = saldo + deposito
                        print("DEPOSITO EFETUADO COM SUCESSO!")
                        break
                
                else:
                    print("PIN INVÁLIDO!")
                    tentativas -= 1
                    print(f"Tentativas restantes {tentativas}")
                    
                if tentativas == 0:
                    print("Tentativas Excedidas. Deposito Inválido! ")
        
        elif opcao == 3:
            tentas = 3
            while tentas > 0:

                sen = int(input("DIGITE O PIN: "))

                if verif_senha(sen):
                    print("""
         ---SAQUE---

                         """)
                    saque = int(input("DIGITE O VALOR QUE DESEJA SACAR: "))

                    if saque <= 0:
                        print("Erro!")
                    
                    elif saque > saldo:
                        print("SALDO INSUFICIENTE!")
                    
                    else:
                        saldo = saldo - saque
                        print("SAQUE EFETUADO COM SUCESSO!")
                        break
                
                else:
                    print("PIN INVÁLIDO!")
                    tentas -= 1
                    print(f"Tentativas restantes {tentas}")

                if tentas == 0:
                    print("Tentativas Excedidas. Saque Inválido! ")

        elif opcao == 4:
            print("""

       ------SAINDO------
 
                  """)
            exit()

        else:
            print("OPÇÃO INVÁLIDA!")