import sys


def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles * 1.60934

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds * 0.453592

def read_float(prompt):
    while True:
        raw = input(prompt).strip().replace("،", ".").replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("مقدار نامعتبر است. لطفاً یک عدد وارد کنید.")

def main():
    print("1. دما")
    print("2. طول")
    print("3. وزن")

    try:
        choice = input("انتخاب کنید: ").strip()

        if choice == "1":
            c = read_float("درجه سانتی‌گراد: ")
            print(f"{c}°C = {celsius_to_fahrenheit(c)}°F")
        elif choice == "2":
            km = read_float("کیلومتر: ")
            print(f"{km} km = {km_to_miles(km)} miles")
        elif choice == "3":
            kg = read_float("کیلوگرم: ")
            print(f"{kg} kg = {kg_to_pounds(kg)} pounds")
        else:
            print("انتخاب نامعتبر.")
            return 1
    except (EOFError, KeyboardInterrupt):
        print("\nعملیات لغو شد.")
        return 130

    return 0

if __name__ == "__main__":
    sys.exit(main())
