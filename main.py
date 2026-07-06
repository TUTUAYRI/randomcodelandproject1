meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            "VDD": "Abreviação da palavra 'verdade'",
            "BISCOITAR": "Postar algo apenas para chamar atenção",
            "HATER": "Pessoa que está constantemente criticando os outros",
            "VLW": "Abreviação da palavra 'valeu'",
            "TARGETTER": "Alguém ou algo que foca em alguém para direcionar odio, ou outras coisas geralmente negativas",
            "GLAZE": "Falar ou aplicar adjetivos bons até de demais para alguém",
            }
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Desculpa, palavra não reconhecida.")
