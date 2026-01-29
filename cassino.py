import os
import random
import time

simbolos = ["🍒", "🍋", "🔔", "⭐", "💎"]

def limpar_tela():
    os.system('cls' if os.name == "nt" else "clear")

def animar_giro(simbolos, voltas=20):
    for _ in range(voltas):
        colunas = [
            random.choice(simbolos),
            random.choice(simbolos),
            random.choice(simbolos)
        ]
        print(f"\r| {colunas[0]} | {colunas[1]} | {colunas[2]} |", end="")
        time.sleep(0.1)

    print()
    return colunas

def mostrar_titulo():
    print("=" * 25)
    print("""
██████╗ █████╗ ███████╗███████╗██╗███╗   ██╗ ██████╗ 
██╔════╝██╔══██╗██╔════╝██╔════╝██║████╗  ██║██╔═══██╗
██║     ███████║███████╗███████╗██║██╔██╗ ██║██║   ██║
██║     ██╔══██║╚════██║╚════██║██║██║╚██╗██║██║   ██║
╚██████╗██║  ██║███████║███████║██║██║ ╚████║╚██████╔╝
 ╚═════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝╚═╝  ╚═══╝ ╚═════╝

              🎰  BEM-VINDO CASSINO   🎰
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")
    print("=" * 25)

def verificar_premio(colunas):
    if colunas[0] == colunas[1] == colunas[2]:
        print("💰 JACKPOT! ganhou tudo e nada ao mesmo tempo kkkk 💰")
    else:
        print("Não foi dessa vez kkkkk")

def jogar():
    while True:
        limpar_tela()
        mostrar_titulo()
        input('\n\nPressione Enter para girar 🎲'.center(40))

        colunas = animar_giro(simbolos)
        verificar_premio(colunas)

        jogar_novamente = input("\nJogar novamente? (s/n): ").lower()
        if jogar_novamente != "s":
            print("Valeu por jogar")
            break

jogar()
