from colorama import Fore

niveis = ["Nivel 1", "Nivel 2", "Nivel 3", "Nivel 4", "Nivel 5"]

valor_registrado = input("Qual é o nível registrado? ")

if valor_registrado in niveis:

    if valor_registrado == niveis[0]:
        print(Fore.RED + "Muito Baixo")

    elif valor_registrado == niveis[1]:
        print(Fore.YELLOW + "Baixo")

    elif valor_registrado == niveis[2]:
        print(Fore.GREEN + "Médio")

    elif valor_registrado == niveis[3]:
        print(Fore.CYAN + "Alto")

    elif valor_registrado == niveis[4]:
        print(Fore.BLUE + "Muito Alto")

else:
    print("Nível inválido")