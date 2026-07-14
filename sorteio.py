import random  # Importa a biblioteca de aleatoriedade

# lista (array) de strings com as dicas para combater a insegurança
dicas = [
    "Respire fundo. Você é mais inteligente do que a sua insegurança tenta te convencer.",
    "Beba um copo de água e foque em apenas uma linha de código por vez.",
    "O segredo do sucesso na TI não é velocidade, é a constância.",
    "Você domina ponteiros em C. O Python para você vai ser fichinha!",
    "No Python, não precisamos nos preocupar em liberar memória com free(). Curta essa paz!",
    "Errar faz parte do processo de aprendizagem. Cada erro é um aprendizado consolidado."
]

# A variável recebe o item sorteado da lista
dica_do_dia = random.choice(dicas)

# Mostra o resultado na tela
print("\n================ DICA DO DIA ================")
print(dica_do_dia)
print("=============================================\n")