print("** MINI SISTEMA DE USUÁRIO **\n")

def cadastro_new_user():
    print("CADASTRO DE NOVOS USUÁRIOS: \n")
    new_username = input("Digite seu username: ")
    new_password = input("!Digite sua nova senha: ")
   
    nova_senha = input("new_usename, ", "confirme sua senha: ")
   
    while new_password != nova_senha:
        new_password = input("Tente novamente! Digite sua nova senha: ")
    print(new_username, ", Você foi cadastrado!")

def user_cadastrado():
    nome_cad = "kemili"
    senha_cad = "123"
                                                                                                                                   
       username_cad = input("Digite seu usuário cadastrado: ")
       password_cad = input("Digite sua senha cadastrada: ")
        
if user_cad == nome_cad:
    while password_cad != senha_cad:
          password_cad = input("Tente novamente! Digite sua senha cadastrada: ")
     print("usuário logado no MINI SYSTEM")
else:
       cadastro_new_user()

def definir_opcao(){
    opcao_inicial = int(input(Digite))
else
    print("Opção não encontrada! Tente novamente mais tarde.")



