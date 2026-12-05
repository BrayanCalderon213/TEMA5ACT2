import Matematicas
import Validaciones


def main() -> None:
    print("=== PROYECTO DE FUNCIONES EN PYTHON ===")
    print("Escribe 'salir' en cualquier momento para terminar.\n")

    while True:
        entrada_radio = input("Ingresa el radio del círculo: ").strip()
        if entrada_radio.lower() == "salir":
            break

        entrada_n = input("Ingresa un número entero (para primo y factorial): ").strip()
        if entrada_n.lower() == "salir":
            break

        entrada_edad = input("Ingresa una edad: ").strip()
        if entrada_edad.lower() == "salir":
            break

        texto = input("Ingresa un texto (para verificar palíndromo): ")
        if texto.strip().lower() == "salir":
            break

        email = input("Ingresa un correo electrónico: ").strip()
        if email.lower() == "salir":
            break

        print("\n--- RESULTADOS ---")

        # Funciones matemáticas: círculo
        try:
            radio = float(entrada_radio)
            area = Matematicas.area_circulo(radio)
            perimetro = Matematicas.perimetro_circulo(radio)
            print(f"Área del círculo:      {area:.4f}")
            print(f"Perímetro del círculo: {perimetro:.4f}")
        except ValueError as e:
            print(f"Error en círculo: {e}")

        # Funciones matemáticas: primo y factorial
        try:
            n = int(entrada_n)
            primo = Matematicas.es_primo(n)
            fact = Matematicas.factorial(n)
            print(f"¿{n} es primo?         {primo}")
            print(f"Factorial de {n}:      {fact}")
        except ValueError as e:
            print(f"Error con el número entero: {e}")

        # Validaciones: edad, palíndromo y correo
        try:
            edad = int(entrada_edad)
            print(f"¿Puede votar?          {Validaciones.puede_votar(edad)}")
        except ValueError:
            print("Error: La edad debe ser un número entero válido.")

        print(f"¿Es palíndromo?        {Validaciones.es_palindromo(texto)}")
        print(f"¿Email válido?         {Validaciones.es_email_valido(email)}")
        print("--------------------\n")

        continuar = input("Presiona Enter para continuar o escribe 'salir' para terminar: ").strip()
        if continuar.lower() == "salir":
            break
        print()

    print("\nPrograma finalizado. ¡Hasta luego!")


if __name__ == "__main__":
    main()