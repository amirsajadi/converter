from conversion_utils import convert_linear


def celsius_to_fahrenheit(c):
    return convert_linear(c, 9 / 5, output_offset=32)


def fahrenheit_to_celsius(f):
    return convert_linear(f, 5 / 9, input_offset=-32)


def km_to_miles(km):
    return convert_linear(km, 0.621371)


def miles_to_km(miles):
    return convert_linear(miles, 1.60934)


def kg_to_pounds(kg):
    return convert_linear(kg, 2.20462)


def pounds_to_kg(pounds):
    return convert_linear(pounds, 0.453592)


CONVERSIONS = {
    "1": ("درجه سانتی‌گراد: ", "°C", "°F", celsius_to_fahrenheit),
    "2": ("کیلومتر: ", " km", " miles", km_to_miles),
    "3": ("کیلوگرم: ", " kg", " pounds", kg_to_pounds),
}


def main():
    print("1. دما")
    print("2. طول")
    print("3. وزن")
    choice = input("انتخاب کنید: ")

    conversion = CONVERSIONS.get(choice)
    if conversion is None:
        print("انتخاب نامعتبر.")
        return

    prompt, source_unit, target_unit, converter = conversion
    value = float(input(prompt))
    print(f"{value}{source_unit} = {converter(value)}{target_unit}")


if __name__ == "__main__":
    main()
