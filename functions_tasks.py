def temperature_advisory(temperature, unit, threshold):

    if unit == "C":
        converted_temperature = (temperature * 9 / 5) + 32

    elif unit == "F":
        converted_temperature = (temperature - 32) * 5 / 9

    else:
        return "Invalid unit"

    if converted_temperature < threshold:
        return "Cold advisory"

    else:
        return "Heat alert"


print(temperature_advisory(40, "C", 100))
print(temperature_advisory(50, "F", 20))


def apply_discount(item_name, original_price, promotional_code):

    if original_price < 0:
        return "Invalid price"

    if promotional_code == "SAVE10":
        discounted_price = original_price - (original_price * 0.10)

    elif promotional_code == "HALFOFF":
        discounted_price = original_price - (original_price * 0.50)

    else:
        discounted_price = original_price

    return discounted_price


print(apply_discount("Bag", 100, "SAVE10"))


def palindrome_prime(number):

    if number <= 1:
        return False

    number_text = str(number)

    reversed_text = ""

    for character in number_text:
        reversed_text = character + reversed_text

    if number_text != reversed_text:
        return False

    divisor = 2

    while divisor * divisor <= number:

        if number % divisor == 0:
            return False

        divisor += 1

    return True


print(palindrome_prime(131))




