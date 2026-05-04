from models.jogo import Jogo
from services.jogo_service import carregar_jogos, salvar_jogos

def main():
    lista = carregar_jogos()

    while True:
        print("\n1- Cadastrar | 2- Listar | 0- Sair")
        op = input("Opção: ")

        if op == "1":
            t = input("Título: ")
            p = input("Plataforma: ")
            a = input("Ano: ")
            
            novo = Jogo(t, p, a)
            lista.append(novo)
            salvar_jogos(lista)
            print("Salvo!")

        elif op == "2":
            print("\n--- Meus Jogos ---")
            for j in lista:
                print(f"{j.titulo} ({j.plataforma}) - {j.ano}")
        
        elif op == "0":
            break

if __name__ == "__main__":
    main()