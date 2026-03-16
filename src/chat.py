from search import search_prompt

def main():

    chain = search_prompt()

    if not chain:
        print("Não foi possível iniciar o chat. Verifique os erros de inicialização.")
        return

    print("\nChat iniciado. Digite 'sair' para encerrar.\n")

    while True:

        pergunta = input("Pergunta: ")

        if pergunta.lower() in ["sair", "exit", "quit"]:
            break

        resposta = chain.invoke(pergunta)

        print("\nResposta:")
        print(resposta)
        print("\n")


if __name__ == "__main__":
    main()