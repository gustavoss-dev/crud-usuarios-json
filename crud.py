import json
import os

ARQUIVO = "usuarios.json"

def carregar_usuarios():
    print("Lendo JSON em:", os.getcwd())
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_usuarios(usuarios):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)

usuarios = carregar_usuarios()

def cadastrar():
    nome = input("Digite o nome: ").capitalize()
    cpf = input("Digite o CPF: ")
    telefone = input("Digite o telefone: ")
    email = input("Digite o email: ")

    if not nome or not cpf or not telefone or not email:
        print("ERRO! Preencha todos os campos.")
        return

    if not cpf.isdigit() or not telefone.isdigit():
        print("ERRO! CPF e telefone devem conter apenas números.")
        return

    usuario = {
        "nome": nome,
        "cpf": cpf,
        "telefone": telefone,
        "email": email
     }

    usuarios.append(usuario)
    salvar_usuarios(usuarios)
    print("Usuário cadastrado com sucesso!")

def listar():
    global usuarios
    usuarios = carregar_usuarios()

    if len(usuarios) == 0:
        print("Nenhum usuário cadastrado.")
        return

    print("\n=== LISTA DE USUÁRIOS ===")
    for i, usuario in enumerate(usuarios, start=1):
        print(
            f"{i} - Nome: {usuario['nome']} | "
            f"CPF: {usuario['cpf']} | "
            f"Telefone: {usuario['telefone']} | "
            f"Email: {usuario['email']}"
        )

    print("\n=== LISTA DE USUÁRIOS ===")
    for i, usuario in enumerate(usuarios, start=1):
        print(f"{i} - Nome: {usuario['nome']} | CPF: {usuario['cpf']} | Telefone: {usuario['telefone']} | Email: {usuario['email']}")

def atualizar():
    nome_busca = input("Nome do usuário para atualizar: ").capitalize()

    for usuario in usuarios:
        if usuario["nome"] == nome_busca:
            usuario["nome"] = input("Novo nome: ").capitalize()
            usuario["cpf"] = input("Novo CPF: ")
            usuario["telefone"] = input("Novo telefone: ")
            usuario["email"] = input("Novo email: ")

            if not usuario["cpf"].isdigit() or not usuario["telefone"].isdigit():
                print("ERRO! CPF e telefone devem conter apenas números.")
                return

            salvar_usuarios(usuarios)
            print("Usuário atualizado com sucesso!")
            return

    print("Usuário não encontrado.")

def deletar():
    nome_busca = input("Nome do usuário para deletar: ").capitalize()

    for usuario in usuarios:
        if usuario["nome"] == nome_busca:
            usuarios.remove(usuario)
            salvar_usuarios(usuarios)
            print("Usuário removido com sucesso!")
            return

    print("Usuário não encontrado.")

while True:
    print("\n=== MENU ===")
    print("1 - Cadastrar")
    print("2 - Listar")
    print("3 - Atualizar")
    print("4 - Deletar")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        atualizar()
    elif opcao == "4":
        deletar()
    elif opcao == "5":
        print("Saindo...")
        break
    else:
        print("Opção inválida.")
