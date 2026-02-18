def entradaDatos():
  dividendo = float(input("Escriba el dividendo: "))
  divisor = float(input("Escriba el divisor: "))
  return dividendo,divisor

def Proceso(dividendo,divisor):
  if divisor == 0:
    print('No se puede dividir por cero')
  else:
    if dividendo % divisor == 0:
      print(f'La división es exacta. Cociente: {dividendo//divisor}')
    else:
      print(f'La división no es exacta. Cociente: {dividendo//divisor} Resto: {dividendo//divisor}')

  return dividendo,divisor

#Llamada a la función
dividendo,divisor = entradaDatos()
dividendo,divisor = Proceso(dividendo,divisor)
  