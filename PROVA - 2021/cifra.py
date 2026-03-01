#abcdefghijklmnopqrstuvxz
consoantes = 'bcdfghjklmnpqrstvxz'
vogal_prox = 'aaeeeiiiiiooooouuuuu'
consoante_certa = "cdfghjklmnpqrstvxzz"

P = input().lower()

cifra = ''

for letra in P:
    cifra = cifra + letra

    if letra in consoantes:
        posicao = consoantes.index(letra)
        if posicao >= 0:
            cifra += vogal_prox[posicao] + consoante_certa[posicao]
print(cifra)


