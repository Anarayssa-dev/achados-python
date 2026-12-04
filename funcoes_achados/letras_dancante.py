#Sentença Dançante: 1º letra: maiuscula, 2º:minúscula, ...
while True:
    try:
        sentenca = list(input())
        assert len(sentenca) >= 1
        n = 0
        indice = 0
        
        for letra in sentenca:
            n += 1
            if letra != ' ':
                if n%2 != 0:
                    sentenca[indice] = letra.upper()
                else:
                    sentenca[indice] = letra.lower()
            else:
                n -= 1
            indice += 1
        print("".join(sentenca))
        
    except:
        break
