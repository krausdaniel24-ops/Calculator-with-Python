"""
Main Menu for the input
"""

# Connection to the Calculator
import calculator


def main():
    """Show the menu and run the chosen calculation"""

    print("----- Willkommen zum Taschenrechner -----")

    last_result = None 

    while True:
        # Programm-Choice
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
            choice = int(input("Geben sie bitte ihre Programm-Auswahl ein :"))
        except ValueError:
            print("Geben sie eine gültige Zahl bitte ein!")
            continue

        try:
            # Addition
            if choice == 1:
                a = get_number(last_result)
                b = get_number(last_result)
                result = calculator.add(a, b)
                print(result)
                last_result = result 

            # Subtraction
            elif choice == 2:
                a = get_number(last_result)
                b = get_number(last_result)            
                result = calculator.subtract(a ,b)
                print(result)
                last_result = result

            # Division
            elif choice == 3:
                a = get_number(last_result)
                b = get_number(last_result)             
                result = calculator.divide(a, b)
                print(result)
                last_result = result

            # Multiplication
            elif choice == 4:
                a = get_number(last_result)
                b = get_number(last_result)
                result = calculator.multiply(a, b)
                print(result)
                last_result = result

            # Floor Divide (Ganzzahlige Divison, Rest fällt weg)
            elif choice == 5:
                a = get_number(last_result)
                b = get_number(last_result)
                result = calculator.floor_divide(a, b)
                print(result)
                last_result = result

            # mod
            elif choice == 6:
                a = get_number(last_result)
                b = get_number(last_result)
                result = calculator.modulo(a, b)
                print(result)
                last_result = result

            # Power (Potenzierung)
            elif choice == 7:
                a = get_number(last_result)
                b = get_number(last_result)               
                result = calculator.power(a, b)
                print(result)
                last_result = result

            # Percentage
            elif choice == 8:
                value = get_number(last_result)
                percentage = get_number(last_result)
                result = calculator.percent(value, percentage)
                print(result)
                last_result = result

            # Absolut 
            elif choice == 9:
                a = get_number(last_result)
                result = calculator.absolut(a)
                print(result)
                last_result = result

            # Even 
            elif choice == 10:
                a = int(get_number(last_result))
                result = calculator.is_even(a)
                print(result)

            # Factorial
            elif choice == 11:
                n = int(get_number(last_result))
                result = calculator.factorial(n)
                print(result)
                last_result = result

            # ggT 
            elif choice == 12:
                a = int(get_number(last_result))
                b = int(get_number(last_result))
                result = calculator.gcd(a, b)
                print(result)
                last_result = result

            # kgV
            elif choice == 13:
                a = int(get_number(last_result))
                b = int(get_number(last_result))
                result = calculator.lcm(a, b)
                print(result)
                last_result = result

            # Prim
            elif choice == 14:
                n = int(get_number(last_result))
                result = calculator.is_prime(n)
                print(result)

            # End
            elif choice == 15:
                break

            else:
                print("Geben sie bitte eine Zahl zwischen 1-15 ein!")

        except ValueError as e:
            print("Fehler:", e)


def get_number(last_result):
    """Ask the user for a number, 'ans' returns the last result"""
    while True:
        choice = input("Geben sie eine Zahl oder 'ans' ein:")
        if choice == "ans":
            if last_result is None:
                print("Es gibt noch kein Ergebnis!")
            else:
                return last_result
        else:
            try:
                return float(choice)
            except ValueError:
                print("Geben sie bitte eine Zahl oder ein Float ein!")
            


if __name__ == "__main__":
    main()