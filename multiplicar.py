numero_a_multiplicar = int(input('Ingrese un numero a multiplicar: '))

resultado = 0
contador = 1

while numero_a_multiplicar >= 1 and numero_a_multiplicar <= 10:
    resultado = numero_a_multiplicar * contador
    print(f'{numero_a_multiplicar} X {contador} = {resultado}')

    contador +=1
    if contador > 10:
        break