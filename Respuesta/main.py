from Menu import Menu_principal

def main():
    Menu_principal()
    
if __name__ == '__main__':
    main()
    
    main.py
    from Ejercicios import Ejercicio_1
    from Ejercicios import Ejercicio_2
    
    
def Menu_principal():
    while True:
        print("In::Menu::")
        print("1.Ejercicio1")
        print("2.Ejercicio2")
        print("3.salir")
        
        
        op = int(input("Ingrese la opción deseada: "))
        match(op):
            case 1:
                Ejercicio_1()
            case 2:
                Ejercicio_2()
            case 3:
                print("Hasta pronto")
                break
            case _:
                print("Ingrese un dato valido")
                
                
                
            
                