def adicionar_contato(lista_contatos, nome_contato, telefone_contato, email_contato):
    contato = {"nome": nome_contato, "telefone": telefone_contato, "email": email_contato, "favorito": False}
    lista_contatos.append(contato)
    print(f"Foi adicionado o contato do {nome_contato} a lista de contatos.")
    return

def exibir_contatos(lista_contatos):
    print("\nLista de contatos:")
    for indice, contato in enumerate(lista_contatos, start=1):
        nome_contato = contato["nome"]
        telefone_contato = contato["telefone"]
        email_contato = contato["email"]
        contato_favorito = "✔" if contato["favorito"] else " "
        print(f"{indice}. Nome: {nome_contato} Telefone: {telefone_contato} E-mail: {email_contato} Favorito: [{contato_favorito}]")
    return

def atualizar_contato(lista_contatos, indice_contato, nome_contato, telefone_contato, email_contato):
    if indice_contato.isdigit():
        indice_ajustado = int(indice_contato) - 1

        if indice_ajustado < len(lista_contatos):
            if nome_contato:
                lista_contatos[indice_ajustado]["nome"] = nome_contato
            if telefone_contato:
                lista_contatos[indice_ajustado]["telefone"] = telefone_contato
            if email_contato:
                lista_contatos[indice_ajustado]["email"] = email_contato
            
            print("Contato atualizado!")
        else:
            print("Você inseriu um número de contato inexistente, favor inserir um número válido.")
    else:
        print("Você inseriu uma letra ou número negativo ao selecionar um contato para editar, favor inserir um número válido.")
    return

def marcar_desmarcar_favorito(lista_contatos, indice_contato):
    if indice_contato.isdigit():
        indice_ajustado = int(indice_contato) - 1

        if indice_ajustado < len(lista_contatos):
            contato = lista_contatos[indice_ajustado]

            if contato["favorito"]:
                contato["favorito"] = False
                print("Contato desmarcado como favorito")
            else:
                contato["favorito"] = True
                print("Contato marcado como favorito")
        else:
            print("Você inseriu um número de contato inexistente, favor inserir um número válido.")
    else:
        print("Você inseriu uma letra ou número negativo ao marcar/desmarcar um contato como favorito, favor inserir um número válido.")
    return

def exibir_contatos_favoritos(lista_contatos):
    print("\nLista de contatos favoritos:")
    indice_contato = 1
    for contato in lista_contatos:
        contato_eh_favorito = contato["favorito"]

        if contato_eh_favorito:
            nome_contato = contato["nome"]
            telefone_contato = contato["telefone"]
            email_contato = contato["email"]
            print(f"{indice_contato}. Nome: {nome_contato} Telefone: {telefone_contato} E-mail: {email_contato} Favorito: [✔]")
            indice_contato += 1
    return

def deletar_contato(lista_contatos, indice_contato):
    if indice_contato.isdigit():
        indice_ajustado = int(indice_contato) - 1

        if indice_ajustado < len(lista_contatos):
            lista_contatos.pop(indice_ajustado)
            print("Contato deletado!")
        else:
            print("Você inseriu um número de contato inexistente, favor inserir um número válido.")
    else:
        print("Você inseriu uma letra ou número negativo ao marcar um contato para deletar, favor inserir um número válido.")
    return

lista_contatos = []
while True:
    print("\nMenu da Agenda:")
    print("1. Adicionar contato")
    print("2. Lista de contatos")
    print("3. Editar contato")
    print("4. marcar/desmarcar como favorito")
    print("5. Lista de favoritos")
    print("6. Deletar contato")
    print("7. Sair")

    escolha = input("\nDigite a sua escolha: ")

    if escolha == "1":
        nome_contato = input("Digite o nome do contato: ")
        telefone_contato = input("Digite o telefone do contato: ")
        email_contato = input("Digite o e-mail do contato: ")
        adicionar_contato(lista_contatos, nome_contato, telefone_contato, email_contato)

    elif escolha == "2":
        exibir_contatos(lista_contatos)

    elif escolha == "3":
        exibir_contatos(lista_contatos)
        indice_contato = input("Digite o número do contato que deseja editar: ")
        nome_atualizado = input("Digite o novo nome(deixe vazio manter o nome atual): ")
        telefone_atualizado = input("Digite o novo telefone(deixe vazio manter o telefone atual): ")
        email_atualizado = input("Digite o novo e-mail(deixe vazio para manter o email atual): ")
        atualizar_contato(lista_contatos, indice_contato, nome_atualizado, telefone_atualizado, email_atualizado)

    elif escolha == "4":
        exibir_contatos(lista_contatos)
        indice_contato = input("Digite o número do contato para marcar ou desmarcar como favorito: ")
        marcar_desmarcar_favorito(lista_contatos, indice_contato)

    elif escolha == "5":
        exibir_contatos_favoritos(lista_contatos)

    elif escolha == "6":
        exibir_contatos(lista_contatos)
        indice_contato = input("Digite o número do contato que deseja deletar: ")
        deletar_contato(lista_contatos, indice_contato)

    elif escolha == "7":
        break

print("Programa finalizado!")