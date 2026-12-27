
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


def celsius_to_kelvin(celsius):
    return celsius + 273.15


def kelvin_to_celsius(kelvin):
    return kelvin - 273.15


def main():
    print("=" * 45)
    print("       TEMPERATURE CONVERTER")
    print("=" * 45)

    while True:
        print("\nSelect Conversion:")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "5":
            print("\nThank you for using Temperature Converter!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice! Please select 1 to 5.")
            continue

        try:
            temperature = float(input("Enter temperature value: "))

            if choice == "1":
                result = celsius_to_fahrenheit(temperature)
                print(f"\n{temperature:.2f}°C = {result:.2f}°F")

            elif choice == "2":
                result = fahrenheit_to_celsius(temperature)
                print(f"\n{temperature:.2f}°F = {result:.2f}°C")

            elif choice == "3":
                if temperature < -273.15:
                    print("Invalid temperature! Below absolute zero.")
                else:
                    result = celsius_to_kelvin(temperature)
                    print(f"\n{temperature:.2f}°C = {result:.2f} K")

            elif choice == "4":
                if temperature < 0:
                    print("Invalid temperature! Kelvin cannot be negative.")
                else:
                    result = kelvin_to_celsius(temperature)
                    print(f"\n{temperature:.2f} K = {result:.2f}°C")

        except ValueError:
            print("Invalid input! Please enter a numeric value.")


if __name__ == "__main__":
    main()
