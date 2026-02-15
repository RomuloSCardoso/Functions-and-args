# def calculadora(a, b):
#     soma = a + b
#     subtracao = a - b
#     multiplicacao = a * b
#     divisao = a / b if b != 0 else None
#     return soma, subtracao, multiplicacao, divisao

# a = int(input("Informe o primeiro número: "))
# b = int(input("Informe o segundo número: "))

# soma, subtracao, multiplicacao, divisao = calculadora(a, b)

# print(calculadora(a, b))

def mensagem(msg):
    print('-' * 30)
    print(msg)
    print('-' * 30)


mensagem("Olá, Mundo!")


def soma(* valores):
    s = 0
    for num in valores:
        s += num
    print(f'Somando os valores {valores} temos {s}')
    

soma(5, 7)


def dobra(lst):
    pos = 0
    while pos < len(lst):
        lst[pos] *= 2
        pos += 1


valores = [1, 2, 3, 4, 5]
dobra(valores)

print(valores)


def contador(i, f, p):
    c = i
    while c <= f:
        print(f'{c} ', end='')
        c += p
    print('FIM!')


contador(2, 10, 2)


def somar(a=2, b=0, c=0):
    s = a + b + c
    print(f'A soma vale {s}')


somar(3, 2)