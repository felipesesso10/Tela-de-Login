# Tela de Login no TERMINAL
print("=" * 40)
print("SISTEMA DE LOGIN - TERMINAL")
print("=" * 40)

# Simula uma "tela" com inputs
def mostrar_tela_login():
    print("\n" + "─" * 40)
    print(" TELA DE LOGIN")
    print("─" * 40)
    
    # Campo para usuário
    print("\n" + "┌" + "─" * 38 + "┐")
    print("│ USUÁRIO:                                     │")
    usuario = input("│ >>> ")
    print("└" + "─" * 38 + "┘")
    
    # Campo para senha
    print("\n" + "┌" + "─" * 38 + "┐")
    print("│ SENHA:                                       │")
    senha = input("│ >>> ")
    print("└" + "─" * 38 + "┘")
    
    return usuario, senha

# Loop principal
while True:
    usuario, senha = mostrar_tela_login()
    
    if usuario and senha:  # Se ambos foram preenchidos
        print(f"\nLogin realizado com sucesso!")
        print(f"   Usuário: {usuario}")
        print(f"   Senha: {'*' * len(senha)}")
        
        opcao = input("\nDeseja fazer novo login? (s/n): ").lower()
        if opcao != 's':
            print("\n Até logo!")
            break
    else:
        print("\n⚠️  Preencha ambos os campos!")
        input("Pressione Enter para continuar...")
        