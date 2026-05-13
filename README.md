# Jogo da Velha

> 🟢 Júnior — Jogo da velha para 2 jogadores no terminal

## Diagrama

```mermaid
flowchart TD
    A([Início]) --> B[Inicializar tabuleiro]
    B --> C[Exibir tabuleiro]
    C --> D[Jogador faz jogada]
    D --> E{Posição válida?}
    E -->|Não| C
    E -->|Sim| F[Marcar posição]
    F --> G{Há vencedor?}
    G -->|Sim| H[Anunciar resultado]
    G -->|Não| C
    H --> I{Jogar de novo?}
    I -->|Sim| B
    I -->|Não| J([Fim])
```

## Tecnologias

- Python 3.11+

## Como usar

```bash
python main.py
```

## Estrutura

```
jogo-velha-py/
└── main.py
```
