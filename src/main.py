from utils import square, is_even, celsius_to_fahrenheit, greet

def main():
    name = input("Enter your name: ")
    print(greet(name))

    number = float(input("Enter a number: "))

    print(f"Square: {square(number)}")

    if is_even(number):
        print(f"{number} is even")
    else:
        print(f"{number} is odd")

    print(f"{number}°C is {celsius_to_fahrenheit(number)}°F")


if __name__ == "__main__":
    main()