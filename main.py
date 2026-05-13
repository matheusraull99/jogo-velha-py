#!/usr/bin/env python3
def board(b):
    for i in range(0,9,3):
        print(f" {b[i]} | {b[i+1]} | {b[i+2]}")
        if i < 6: print("---+---+---")

def winner(b):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,c,d in wins:
        if b[a]==b[c]==b[d] and b[a]!=" ": return b[a]
    return "empate" if " " not in b else None

def main():
    while True:
        b = [" "]*9
        players = ["X","O"]
        turn = 0
        print("\n=== Jogo da Velha ===")
        while True:
            board(b)
            p = players[turn%2]
            try:
                pos = int(input(f"Jogador {p}, escolha (1-9): "))-1
                if b[pos] != " ": print("Posição ocupada!"); continue
            except (ValueError,IndexError): print("Inválido"); continue
            b[pos] = p
            w = winner(b)
            if w:
                board(b)
                print(f"{'Empate!' if w=='empate' else f'Jogador {w} venceu!'}")
                break
            turn += 1
        if input("\nJogar novamente? (s/n): ").lower() != "s": break

if __name__ == "__main__":
    main()
