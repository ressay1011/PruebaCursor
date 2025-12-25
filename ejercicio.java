import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class ejercicio {

  // Función para calcular los primeros 'n' números primos
  private static List<Integer> calcularPrimos(int n) {
    List<Integer> primos = new ArrayList<>();
    int num = 2;
    while (primos.size() < n) {
      if (esPrimo(num)) {
        primos.add(num);
      }
      num++;
    }
    return primos;
  }

  // Función auxiliar para verificar si un número es primo
  private static boolean esPrimo(int number) {
    if (number <= 1) {
      return false;
    }
    for (int i = 2; i * i <= number; i++) {
      if (number % i == 0) {
        return false;
      }
    }
    return true;
  }

  // Función para dividir dos números.
  // Esta función toma dos argumentos, num1 y num2, y retorna el resultado de su
  // división.
  // Maneja el error de división por cero, retornando un mensaje de error en ese
  // caso.
  private static String dividirNumeros(double num1, double num2) {
    if (num2 == 0) {
      return "Error: No se puede dividir por cero.";
    } else {
      return String.valueOf(num1 / num2);
    }
  }

  public static void main(String[] args) {
    Scanner scanner = new Scanner(System.in);

    // Solicita al usuario la cantidad de números primos a calcular
    System.out.print("Ingrese la cantidad de números primos a calcular: ");
    int n = scanner.nextInt();
    scanner.nextLine(); // Limpiar el buffer

    // Llama a la función calcularPrimos para obtener los primos
    List<Integer> primos = calcularPrimos(n);
    // Imprime los primeros 'n' números primos
    System.out.println("Los primeros " + n + " números primos son: " + primos);

    // Solicita al usuario dos números para la división
    System.out.print("Ingrese el primer número para dividir: ");
    int num1 = scanner.nextInt();
    scanner.nextLine(); // Limpiar el buffer
    System.out.print("Ingrese el segundo número para dividir: ");
    int num2 = scanner.nextInt();
    scanner.nextLine(); // Limpiar el buffer

    // Llama a la función dividirNumeros y imprime el resultado
    String resultadoDivision = dividirNumeros(num1, num2);
    System.out.println("El resultado de la división es: " + resultadoDivision);

    scanner.close();
  }
}
