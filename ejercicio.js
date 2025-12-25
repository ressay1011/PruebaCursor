// Para usar 'prompt-sync' en Node.js, necesitas instalarlo:
// npm install prompt-sync
const prompt = require("prompt-sync")({ sigint: true });

// Función para calcular los primeros 'n' números primos
function calcularPrimos(n) {
  let primos = [];
  let num = 2;
  while (primos.length < n) {
    let esPrimo = true;
    for (let i = 2; i <= Math.sqrt(num); i++) {
      if (num % i === 0) {
        esPrimo = false;
        break;
      }
    }
    if (esPrimo) {
      primos.push(num);
    }
    num++;
  }
  return primos;
}

// Función para dividir dos números.
// Esta función toma dos argumentos, num1 y num2, y retorna el resultado de su división.
// Maneja el error de división por cero, retornando un mensaje de error en ese caso.
function dividirNumeros(num1, num2) {
  if (num2 === 0) {
    return "Error: No se puede dividir por cero.";
  } else {
    return num1 / num2;
  }
}

// Bloque principal que se ejecuta cuando el script es invocado directamente
(function () {
  // Solicita al usuario la cantidad de números primos a calcular
  let n = parseInt(
    prompt("Ingrese la cantidad de números primos a calcular: ")
  );

  // Llama a la función calcularPrimos para obtener los primos
  let primos = calcularPrimos(n);
  // Imprime los primeros 'n' números primos
  console.log(`Los primeros ${n} números primos son: ${primos}`);

  // Solicita al usuario dos números para la división
  let num1 = parseFloat(prompt("Ingrese el primer número para dividir: "));
  let num2 = parseFloat(prompt("Ingrese el segundo número para dividir: "));

  // Llama a la función dividirNumeros y imprime el resultado
  let resultadoDivision = dividirNumeros(num1, num2);
  console.log(`El resultado de la división es: ${resultadoDivision}`);
})();
