lista_numeros = []

num1 = 0
num2 = 0

print('CALCULADORA')

opcion = int(input('Ingrese una opcion: '))

while opcion !=5:


  match opcion:
    case 1:
      print('Usted esta sumando. ')
      num1 = int(input('Ingrese el primer numero'))
      num2 = int(input('Ingrese el segundo numero'))

      resultado = num1 + num2
      break
    case 2:
      print('Usted esta restando. ')
      num1 = int(input('Ingrese el primer numero'))
      num2 = int(input('Ingrese el segundo numero'))

      break
    case 3:
      print('Usted esta multiplicando. ')
      num1 = int(input('Ingrese el primer numero'))
      num2 = int(input('Ingrese el segundo numero'))

      break
    case 4:
      print('Usted esta dividiendo. ')
      num1 = int(input('Ingrese el primer numero'))
      num2 = int(input('Ingrese el segundo numero'))

      break

