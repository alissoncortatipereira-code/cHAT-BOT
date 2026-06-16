import time

print("==============================")
print("BEM VINDO A OFICINA DE CHATBOT")
print("==============================")
time.sleep(1)

# O "Coração" do Bot (Loop que mantém ele vivo)
while True:
    print("\n------------------------------------------------")
    print("Olá! Eu sou o PauloBot. Como posso te ajudar hoje?")
    print("1 - Horários de Aulas")
    print("2 - Calendário de Provas")
    print("3 - Falar com a Secretaria")
    print("4 - Desligar Bot")
    print("------------------------------------------------\n")

    # O "Ouvido" do Bot (Captura o que o usuário digita)
    opcao = input("Digite o número da sua opção: ")

    # O "Cérebro" do Bot (Tomada de Decisão)
    if opcao == "1":
        print("\n[PauloBot]: As aulas acontecem de Segunda a Sexta, das 13h às 17h30.")
        time.sleep(2)
        
    elif opcao == "2":
        print("\n[PauloBot]: As semanas de prova serão na primeira semana de Julho.")
        time.sleep(2)
        
    elif opcao == "3":
        print("\n[PauloBot]: Para falar com a secretaria, ligue para (44 9999-9999).")
        time.sleep(2)
        
    elif opcao == "4":
        print("\n[PauloBot]: Obrigado por conversar comigo, tchau!")
        time.sleep(2)
        break  # Quebra o loop , desliga o Bot
        
    else:
        print("\n[PauloBot]: Opção inválida! Por favor, digite um número de 1 a 4.")
        time.sleep(2) # Dá uma pausa para o Bot parecer "humano"
