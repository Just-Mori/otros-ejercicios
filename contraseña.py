clave_correcta = 'Python123'

intentos = ["Hola", "python123", "Python123"]

i = 0
acceso = False

while i < 3 and i < len(intentos):
    if intentos[i] == clave_correcta:
     acceso = True
     break

else:
    print("Intento", i + 1, "incorrecto")
    i += intentos


if acceso:
 print("Acceso concedido")