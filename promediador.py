def calcular_promedio_infinito_con_conteo():
    """
    Calcula el promedio, memoriza y cuenta los números ingresados continuamente.
    """
    numeros = []
    print("Ingresa números para calcular el promedio en tiempo real.")
    print("El programa memorizará todos los números ingresados.")
    print("Para salir, cierra el programa manualmente (Ctrl+C en la terminal).")

    while True:
        try:
            entrada = input("Ingresa un número: ")
            
            # Convierte la entrada a un número flotante
            numero = float(entrada)
            numeros.append(numero)
            
            # Muestra el conteo, la lista de números y el promedio en tiempo real
            if numeros:
                conteo = len(numeros)
                promedio_actual = sum(numeros) / conteo
                
                print(f"Total de números ingresados hasta ahora: {conteo}")
                print(f"Números ingresados: {', '.join(map(str, numeros))}")
                print(f"El promedio actual es: {promedio_actual:.2f}\n")
            
        except ValueError:
            print("Entrada inválida. Por favor, ingresa solo números.")
        except KeyboardInterrupt:
            # Captura Ctrl+C para finalizar sin error
            print("\nPrograma finalizado por el usuario.")
            break

if __name__ == "__main__":
    calcular_promedio_infinito_con_conteo()
