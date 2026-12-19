"""
Main Menu for the input
"""

# Connection to the Calculator
import calculator


def main():
    print("----- Willkommen zum Taschenrechner -----")

    while True:
        print("--- 1.Addition")
        print("--- 2.Subtraktion")
        print("--- 3.Division")
        print("--- 4.Multiplikation")
        print("--- 5.Ganzzahlige Division")
        print("--- 6.Rest-Rechner")
        print("--- 7.Potenzierung")
        print("--- 8.Prozent Rechner")
        print("--- 9.Betrag")
        print("--- 10.Gerade/Ungerade Rechner")
        print("--- 11.Fakultät")
        print("--- 12.GgT")
        print("--- 13.KgV")
        print("--- 14.Primzahl Rechner")
        print()
        print("--- 15.Beenden ---")
        
        try:
            choice = int(input("Geben sie bitte ihre Programm-Auwahl ein :"))


            if choice == 1:
                a = float(input("Geben Sie ihr a (Kommazahl mit Punkt -> 1.0) ein: "))
                b = float(input("Geben Sie ihr b (Kommazahl mit Punkt -> 1.0) ein: "))
                result = calculator.add(a, b)
                print(result)

            elif choice == 2:
                a = float(input("Geben Sie ihr a (Kommazahl mit Punkt -> 1.0) ein: "))
                b = float(input("Geben Sie ihr b (Kommazahl mit Punkt -> 1.0) ein: "))                
                result = calculator.subtract(a ,b)
                print(result)

            elif choice == 3:
                a = float(input("Geben Sie ihr a (Kommazahl mit Punkt -> 1.0) ein: "))
                b = float(input("Geben Sie ihr b (Kommazahl mit Punkt -> 1.0) ein: "))                
                result = calculator.divide(a, b)
                print(result)

            elif choice == 4:
                a = float(input("Geben Sie ihr a (Kommazahl mit Punkt -> 1.0) ein: "))
                b = float(input("Geben Sie ihr b (Kommazahl mit Punkt -> 1.0) ein: "))
                result = calculator.multiply(a, b)
                print(result)

            elif choice == 5:
                a = float(input("Geben Sie ihr a (Kommazahl mit Punkt -> 1.0) ein: "))
                b = float(input("Geben Sie ihr b (Teiler/Modulo) (Kommazahl mit Punkt -> 1.0) ein: "))
                result = calculator.floor_divide(a, b)
                print(result)

            elif choice == 6:
                a = float(input("Geben Sie ihr a (Zahl) (Kommazahl mit Punkt -> 1.0) ein: "))
                b = float(input("Geben Sie ihr b (Modulo) (Kommazahl mit Punkt -> 1.0) ein: "))
                result = calculator.modulo(a, b)
                print(result)

            elif choice == 7:
                a = float(input("Geben Sie ihr a (Basis) (Kommazahl mit Punkt -> 1.0) ein: "))
                b = float(input("Geben Sie ihr b (Exponent) (Kommazahl mit Punkt -> 1.0) ein: "))                
                result = calculator.power(a, b)
                print(result)

            elif choice == 8:
                value = float(input("Geben Sie ihren Wert ein: "))
                percentage = int(input("Geben Sie ihren Prozentwert ein: "))
                result = calculator.percent(value, percentage)
                print(result)

            elif choice == 9:
                a = float(input("Geben Sie ihr a als Betrag ein: "))
                result = calculator.absolut(a)
                print(result)

            elif choice == 10:
                a = int(input("Geben Sie ihr a, zur Überprüfung ob es gerade oder ungerade ist ein: "))
                result = calculator.is_even(a)
                print(result)

            elif choice == 11:
                n = int(input("Geben Sie ein n, für die Fakultäts-Rechnung ein: "))
                result = calculator.factorial(n)
                print(result)

            elif choice == 12:
                a = int(input("Geben Sie ihre erste Zahl ein: "))
                b = int(input("Geben Sie ihre zweite Zahl ein: "))
                result = calculator.gcd(a, b)
                print(result)

            elif choice == 13:
                a = int(input("Geben sie ein a, für die erste Zahl ein: "))
                b = int(input("Geben sie ein b, für die zweite Zahl ein: "))
                result = calculator.lcm(a, b)
                print(result)

            elif choice == 14:
                n = int(input("Geben Sie ihr n ein, für den Primzahltest: "))
                result = calculator.is_prime(n)
                print(result)

            elif choice == 15:
                break

            else:
                print("Geben sie bitte eine Zahl zwischen 1-15 ein!")

        except ValueError:
            print("Geben sie eine gültige Zahl ein!")




if __name__ == "__main__":
    main()