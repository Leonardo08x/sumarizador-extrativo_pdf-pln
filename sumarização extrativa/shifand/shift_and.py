def shift_and(texto, padrao):
    m,n = len(padrao),len(texto)
    highlight,mascaras = [],{}
    for i, char in enumerate(padrao):

        mascaras[char] = mascaras.get(char, 0) | (1 << i)
    #print(mascaras)
    r = 0
    for i in range(n):
        char_atual = texto[i]
        mask_char = mascaras.get(char_atual, 0)
        r = ((r << 1) | 1) & mask_char
        if r & (1 << (m - 1)):
            print(f"Padrão encontrado no índice {i - m + 1}")
            print(texto[i - m + 1:i+1])
            #append indicie onde começa e indice onde acaba
            highlight.append((i - m + 1,i+1))
    return highlight if len(highlight) != 0 else "Padrão não encontrado"
