import random


def imprime_mensagem_abertura():
    print('*********************************')
    print('*** Bem vindo ao jogo da Forca! ***')
    print('*********************************')


def carrega_palavra_secreta():
    with open('palavras.txt', 'r', encoding='utf-8') as arquivo:
        palavras = [linha.strip() for linha in arquivo if linha.strip()]

    numero = random.randrange(0, len(palavras))
    return palavras[numero].upper()


def inicializa_letras_acertadas(palavra):
    return ['_' for _ in palavra]


def pede_chute():
    chute = input('Qual letra? ')
    return chute.strip().upper()


def marca_chute_correto(chute, letras_acertadas, palavra_secreta):
    """Marca letra(s) correta(s) e retorna True se o chute acertou ao menos uma letra."""
    acertou = False
    for i, letra in enumerate(palavra_secreta):
        if chute == letra:
            letras_acertadas[i] = letra
            acertou = True
    return acertou


def imprime_mensagem_vencedor():
    print('\nVocê ganhou!')


def imprime_mensagem_perdedor():
    print('\nVocê perdeu!')


def jogar():
    imprime_mensagem_abertura()

    palavra_secreta = carrega_palavra_secreta()
    letras_acertadas = inicializa_letras_acertadas(palavra_secreta)

    enforcou = False
    acertou = False
    erros = 0

    while not enforcou and not acertou:
        print('\n' + ' '.join(letras_acertadas))

        chute = pede_chute()

        if marca_chute_correto(chute, letras_acertadas, palavra_secreta):
            print('Boa! Você acertou uma letra.')
        else:
            erros += 1
            print(f'Você errou! Erros: {erros} de 6.')

        enforcou = erros == 6
        acertou = '_' not in letras_acertadas

    if acertou:
        imprime_mensagem_vencedor()
    else:
        imprime_mensagem_perdedor()

    print(f'A palavra era: {palavra_secreta}')


if __name__ == '__main__':
    jogar()

