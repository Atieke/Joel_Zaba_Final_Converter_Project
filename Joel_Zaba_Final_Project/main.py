# Author: Joel Zaba
# CS-1410 Final Project
# UNiversal Unit Converter (UNUC)

from converters import (
    ConversionCategory,
    ConverterFactory,
    ConversionError,
)


def print_main_menu() -> None:
    """Display the main category selection menu."""
    print("\n=== Universal Unit Converter ===")
    print("1) Length")
    print("2) Mass")
    print("3) Volume")
    print("4) Temperature")
    print("Q) Quit")


def print_units_for_category(category: ConversionCategory) -> None:
    """Print the list of supported units for the chosen category."""
    if category == ConversionCategory.LENGTH:
        print("\nLength units:")
        print("  1D: m, km, cm, mm, in, ft, yd, mi")
        print("  2D (area): m2, m^2, cm2, cm^2, km2, km^2, etc.")
        print("  3D (volume from length): m3, m^3, cm3, cm^3, etc.")
        print("  Note: You must keep dimensions consistent (m2 -> cm2, not m2 -> m3).")
    elif category == ConversionCategory.MASS:
        print("\nMass units:")
        print("  g, kg, oz, lb")
    elif category == ConversionCategory.VOLUME:
        print("\nLiquid volume units:")
        print("  ml, l, fl_oz, cup, pint, quart, gal")
    elif category == ConversionCategory.TEMPERATURE:
        print("\nTemperature units:")
        print("  C  (Celsius)")
        print("  F  (Fahrenheit)")
        print("  K  (Kelvin)")


def get_category(choice: str) -> ConversionCategory | None:
    """Map a menu choice to a ConversionCategory enum value."""
    mapping = {
        "1": ConversionCategory.LENGTH,
        "2": ConversionCategory.MASS,
        "3": ConversionCategory.VOLUME,
        "4": ConversionCategory.TEMPERATURE,
    }
    return mapping.get(choice)


def main() -> None:
    """Run the main loop of the converter program."""
    print("Welcome to the Universal Unit Converter!")

    while True:
        print_main_menu()
        choice = input("Select category (1–4 or Q): ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break

        category = get_category(choice)
        if category is None:
            print("Invalid choice. Please select 1, 2, 3, 4, or Q.")
            continue

        # Show which units are available for that category
        print_units_for_category(category)

        # Read the numeric value to convert
        raw_value = input("\nEnter numeric value to convert: ").strip()
        try:
            value = float(raw_value)
        except ValueError:
            print("Error: value must be a number.")
            continue

        # Read units (user must know which ones are valid from the list printed above)
        from_unit = input("Convert FROM unit (e.g., km, cm2, m^3, C): ").strip()
        to_unit = input("Convert TO   unit (e.g., m, ft, m2, F): ").strip()

        try:
            converter = ConverterFactory.create_converter(category)
            result = converter.convert(value, from_unit, to_unit)
        except (ValueError, ConversionError) as e:
            print(f"\nError: {e}")
            continue

        print(f"\nRESULT: {value} {from_unit} = {result} {to_unit}\n")

        again = input("Convert another value in this program? (y/n): ").strip().lower()
        if again != "y":
            print("\nReturning to main menu...\n")


if __name__ == "__main__":
    main()
