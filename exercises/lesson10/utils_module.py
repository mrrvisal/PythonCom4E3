def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def is_even(number):
    return number % 2 == 0


def average(numbers):
    if not numbers:
        raise ValueError("numbers must not be empty")
    return sum(numbers) / len(numbers)
