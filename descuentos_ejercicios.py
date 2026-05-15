valor_medicamentos_base = 60_000
valor_despacho_base = 8_000

edad = int(input('Ingrese su edad: '))
tramo = input('Ingrese su tramos(A,B,C o D) ').upper()

descuento_med = 0

descuento_despacho = 0

if edad <= 30:
    if tramo == "A" or tramo == "B":

     descuento_med = 0.18
    
    elif tramo == "C" or tramo == "D":

     descuento_med = 0.12

    else: print('Opcion no valida, intente nuevamente.')

elif edad > 30 and edad <= 60:
  if tramo == "A" or tramo == "B":
     descuento_med = 0.12
    
  elif tramo == "C" or tramo == "D":
     descuento_med = 0.08

  else: print('Opcion no valida. ')

elif edad > 60 and edad < 90:
      if tramo == "A" or tramo == "B":
       descuento_med = 0.30
      elif tramo == "C" or tramo == "D":
       descuento_med = 0.40
      else: print('Opcion no valida. ')

else: print('edad no manejada, intente nuevamente.')

valor_final_med = int(valor_medicamentos_base * (1 - descuento_med))

valor_final_despacho = int (valor_despacho_base * (1 - descuento_despacho))

print (f"El valor de medicamentos es: {valor_final_med}")

print (f"El valor del despacho es: {valor_final_despacho}")

