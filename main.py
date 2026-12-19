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
                a = int(input("Geben sie "))
                calculator.add()

            if choice == 2:
                calculator.subtract()

            if choice == 3:
                calculator.divide()

            if choice == 4:
                calculator.multiply()

            if choice == 5:
                calculator.floor_divide()

            if choice == 6:
                calculator.modulo()

            if choice == 7:
                calculator.power()

            if choice == 8:
                calculator.percent()

            if choice == 9:
                calculator.absolut()

            if choice == 10:
                calculator.is_even()

            if choice == 11:
                calculator.factorial()

            if choice == 12:
                calculator.gcd()

            if choice == 13:
                calculator.lcm()

            if choice == 14:
                calculator.is_prime()

            if choice == 15:
                break

            else:
                print("Geben sie bitte eine Zahl zwischen 1-15 ein!")

        except ValueError:
            print("Geben sie eine gültige Zahl ein!")




if __name__ == "__main__":
    main()