# Importa el módulo math para usar funciones matemáticas como isqrt
import math

# Define una función para calcular los primeros 'n' números primos
def calcular_primos(n):
  # Inicializa una lista vacía para almacenar los números primos encontrados
  primos = []
  # Inicializa el número a verificar desde 2, ya que es el primer número primo
  num = 2
  # Bucle que continúa hasta que se encuentren 'n' números primos
  while len(primos) < n:
    # Comprueba si el número actual es primo
    # Utiliza all() para verificar si num no es divisible por ningún número desde 2 hasta la raíz cuadrada de num
    if all(num % i != 0 for i in range(2, int(math.isqrt(num)) + 1)):
      # Si num es primo, lo agrega a la lista de primos
      primos.append(num)
    # Incrementa num para verificar el siguiente número
    num += 1
  # Retorna la lista de números primos
  return primos

# Define una función para dividir dos números.
# Esta función toma dos argumentos, num1 y num2, y retorna el resultado de su división.
# Maneja el error de división por cero, retornando un mensaje de error en ese caso.
def dividir_numeros(num1, num2):
  try:
    return num1 / num2
  except ZeroDivisionError:
    return "Error: No se puede dividir por cero."


# Bloque principal que se ejecuta cuando el script es invocado directamente
if __name__ == "__main__":
  # Solicita al usuario la cantidad de números primos a calcular
  n = int(input("Ingrese la cantidad de números primos a calcular: "))
  # Llama a la función calcular_primos para obtener los primos
  primos = calcular_primos(n)
  # Imprime los primeros 'n' números primos
  print(f"Los primeros {n} números primos son: {primos}")

  # Solicita al usuario dos números para la división
  num1 = int(input("Ingrese el primer número para dividir: "))
  num2 = int(input("Ingrese el segundo número para dividir: "))
  # Llama a la función dividir_numeros y imprime el resultado
  resultado_division = dividir_numeros(num1, num2)
  print(f"El resultado de la división es: {resultado_division}")

