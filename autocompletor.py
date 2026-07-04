palavras = [
    "abacate", "abacaxi", "abelha", "amarelo", "amizade", 
    "banana", "barco", "bicicleta", "bola", "borboleta",
    "cachorro", "café", "carro", "casa", "computador", 
    "desenvolvedor", "dinossauro", "diamante", "doce",
    "elefante", "escola", "espaço", "esperança", "estrela",
    "feliz", "festa", "fogo", "floresta", "futebol",
    "gato", "girassol", "guitarra", "geladeira",
    "história", "helicóptero", "hipopótamo",
    "ilha", "inverno", "internet", "irmão",
    "janela", "jogo", "jacaré", "jardim",
    "laranja", "leão", "limão", "livro", "luz",
    "maçã", "melancia", "montanha", "música", "mundo",
    "navio", "nuvem", "natureza", "noite",
    "oceano", "olho", "ônibus", "ouro",
    "piano", "planeta", "praia", "pássaro", "programação",
    "queijo", "quadro", "quarto",
    "relógio", "rato", "rio", "roda",
    "sapato", "sol", "sorvete", "suco",
    "teclado", "tempo", "tartaruga", "telefone",
    "universo", "urso", "uva",
    "vaca", "vento", "viagem", "vidro",
    "xícara", "xadrez", "xarope",
    "zebra", "zoológico", "zangão"
]


def autocompletor(resposta,dicionario):
    """
    Essa função funciona para fazer o autocompletor
    nas chaves principais do dicionário, transformando
    elas em uma lista e então usando a função: 
    autocompletor_lista
    """
    lista_chaves = []
    for key in dicionario.keys():
       lista_chaves.append(key) 
    resp = autocompletor_lista(resposta,lista_chaves)
    return resp

def autocompletor_campo(resposta,dicionario,campo):
    """
    Essa função funciona para fazer o autocompletor
    de um campo especifico do dicionário, transformando
    os valores do campo numa lista e então usando a função: 
    autocompletor_lista
    """
    lista_valores = []
    for key in dicionario:
        lista_valores.append(dicionario[key][campo])
    resp = autocompletor_lista(resposta,lista_valores)
    return resp

def autocompletor_lista(resposta,lista):
    """
    Essa função foi criada para verificar uma dada resposta
    digitada pelo usuário e verificar a palavra que mais se
    parece com aquela digitada e completar ela, com 3 modos
    >>> Normal (Usuário digitou perfeitamente)
    >>> Case Sensitive (O problema foi de Case Sensitive)
    >>> Procurar (Realmente procurar a correspondência)
    1° Retorna a palavra digitada normal
    2° Retorna a palavra que não foi identificada antes
    3° Retorna a palavra que mais se assemelha a digitada
    Mas o usuário tem a opção de aceitar ou não a suges-
    tão, caso não, é retornada a resposta original
    """
    if (resposta in lista): #O usuário digitou perfeitamente
        return resposta
    else:
        # Esse sistema verifica se o usuário digitou alguma resposta 
        # que não foi aceita por case sensitive no Python, então eu 
        # crio uma cópia da lista original (lista2) na qual todos os
        # elementos são minusculos, e mudo a resposta do usuário tam-
        # bem para ser toda minuscula, e se achar, será o mesmo índice
        # da lista original então retornará o elemento de mesmo índice
        # da lista original
        lista2 = []
        resposta2 = resposta.lower()        
        for e in lista: #Cópia minuscula
            lista2.append(e.lower()) 

        indice = None   #Já declaro antes para evitar
        achou = False   #erro na linha do "if"
        for i, elemento in enumerate(lista2):
            if elemento == resposta2:
                indice = i 
                achou = True 
                break
        if achou: #O problema era case sensitive
            resposta = lista[indice]
            return resposta
        else: # O usuário digitou errado mesmo

        # Para isso há 4 sistemas do pontuação sendo eles:
        # - Letra: TODA letra igual comparada ganha 1 ponto
        #
        # - Indice: CASO tenha letras iguais, verificar se o indice
        #           delas também é igual, sendo isso ganha +1 ponto
        #           para cada letra na mesma posição
        #
        # - Tamanho: Há um cálculo para verificar a semelhança do
        #           tamanho da palavra sendo ele dado em float:
        #           * ponto = abs(diferença - 10) / 10
        #           Maior a diferença, menor a pontuação
        #
        # - Ordem (Desempate): caso eu tenha palavras de mesma pontuação
        #                      tenho que escolher dentre as apresentadas
        #                      a que melhor se parece, deixando ao usuário
        #                      escolher 
            maior = 0
            indices = [] #Indices da lista que tem a mesma pontuação máxima
            indice_valido = [] #Evitar erro de index out of range
            for x in range(len(resposta2)):
                indice_valido.append(x) 
            
            for i, palavra in enumerate(lista2): #Listar todas as palavras na lista
                pontuacao = 0

                diferenca = abs(len(resposta2) - len(palavra)) #Calculo do Tamanho
                tam = (abs(diferenca - 10)) / 10
                pontuacao += tam

                resp2_copia = list(resposta2) #Usado para remover uma letra dada igual

                for i2, letra in enumerate(palavra): #Percorrer as letras da palavra
                    if letra in resp2_copia: #Letra Igual
                        pontuacao += 1      
                    
                        if (i2 in indice_valido) and (letra == resposta2[i2]): #Posição Índice Igual
                            pontuacao += 1 

                        resp2_copia.remove(letra) #Remover a letra

                     
                if pontuacao > maior: #Tem como fazer isso numa única verificação
                    maior = pontuacao #mas eu prefiro assim para legibilidade... 
                    indices.clear()
                    indices.append(i)
                elif pontuacao == maior:
                    indices.append(i)

            if len(indices) == 1: #Única palavra com a maior pontuação
                sim_nao = input(f'Você quis dizer {lista[indices[0]]}? [S/N] >>> ')
                if (sim_nao.lower()) == 's':
                    resposta2 = lista[indices[0]]
                    return resposta2 
                else:
                    print('Ok, retornando a resposta original')
                    return resposta
            else: #EMPATE / Várias palavras com a mesma pontuação
                print()
                print('_' * 50)
                for posicao, i in enumerate(indices):
                    print(f'| [{(posicao + 1):02}] {lista[i]}')
                print('| [00] Cancelar')
                print('_' * 50)
                print()

                escolha = input('Qual opção condiz mais com sua resposta? >>> ')
                valido = []
                for x in range(len(indices) + 1): #Opções válidas...
                    valido.append(str(x)) #Evitar problema de comparação inteiro com string
                if (escolha == '0') or not(escolha in valido): 
                    msg1 = ('Opção Inválida, ') 
                    msg2 = ('Selecionado cancelamento do autocompletor...')
                    msg3 = msg1 + msg2 if (escolha != '0') else msg2
                    print(msg3)
                    return resposta

                else: #DESEMPATE
                    escolha = indices[int(escolha) - 1] #Converte o número escolhido no indice da lista indices
                    resposta2 = lista[escolha]          #Converte o indice no elemento da lista original
                    return resposta2


