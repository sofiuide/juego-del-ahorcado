
import random

# 1. Banco de palabras de frutas
frutas = [
    "manzana",
    "pera",
    "naranja",
    "banana",
    "sandia",
    "mango",
    "uva",
    "melon",
    "papaya",
    "limon"
]

# 2. Seleccionar una fruta aleatoria
palabra = random.choice(frutas)

# 3. Crear una lista de letras descubiertas
letras_adivinadas = []

# 4. Definir los intentos disponibles
intentos = 6

# 5. Mostrar el mensaje de bienvenida
print("================================")
print("     JUEGO DEL AHORCADO")
print("================================")
print("Adivina la fruta secreta.")
print("Tienes 6 intentos disponibles.")

# 6. Iniciar el juego
while intentos > 0:

    # Mostrar las letras descubiertas
    palabra_oculta = ""

    for letra in palabra:
        if letra in letras_adivinadas:
            palabra_oculta += letra + " "
        else:
            palabra_oculta += "_ "

    print("\nFruta:", palabra_oculta)
    print("Intentos restantes:", intentos)

    # Comprobar si se descubrió toda la palabra
    if all(letra in letras_adivinadas for letra in palabra):
        print("\n¡FELICIDADES! ¡GANASTE!")
        break

    # Solicitar una letra al jugador
    letra = input("Ingresa una letra: ").lower().strip()

    # Validar que se ingrese una sola letra
    if len(letra) != 1 or not letra.isalpha():
        print("Ingresa solamente una letra.")
        continue

    # Comprobar si la letra ya fue utilizada
    if letra in letras_adivinadas:
        print("Ya utilizaste esa letra.")
        continue

    # Guardar la letra ingresada
    letras_adivinadas.append(letra)

    # Comprobar si la letra pertenece a la fruta
    if letra in palabra:
        print("¡Correcto! La letra existe.")
    else:
        print("Incorrecto. Pierdes un intento.")
        intentos -= 1

# 7. Comprobar si el jugador perdió
if intentos == 0:
    print("\n¡PERDISTE!")
    print("La fruta correcta era:", palabra)

print("\nFin del juego.")
