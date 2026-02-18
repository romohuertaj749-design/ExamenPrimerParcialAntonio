def entradaDatos():
  print('Ecuación AX + B = 0')
  A = float(input('Escriba el valor de coeficiente A: '))
  B = float(input('Escriva el valor de coeficiente B: '))
  return A,B

def solucion(A,B):
  if A == 0 and B == 0:
    print('Todos los numeros son solucion')
  else:
    if A == 0:
      print('La ecuancaion no tiene solucion')
    else:
      x = -B / A
      print(f'La ecuacion tiene una solucion: {x}')

  return A,B
#Llamada a la funcion
A,B = entradaDatos()
solucion(A,B)