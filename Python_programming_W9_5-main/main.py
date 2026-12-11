########################################################
# Task A9_T5
# Developer First_name Last_name
# Date 2026-10-26
########################################################


def askColor(PName: str) -> int:
    raw_value = input("Insert {}: ".format(PName))
    value_text = raw_value.strip()
    if not value_text or not (
        value_text.isdecimal()
        or (value_text[0] in "+-" and value_text[1:].isdecimal())
    ):
        print('"{}" is non-numeric value.'.format(raw_value))
        raise ValueError("Color is not an integer.")

    value = int(value_text)
    if value < 0 or value > 255:
        print('Value "{}" is out of the range 0-255.'.format(raw_value))
        raise ValueError("Color is out of range.")
    return value


def main() -> None:
    print("Program starting.")
    try:
        red = askColor("red")
        green = askColor("green")
        blue = askColor("blue")
    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")
    else:
        print("RGB Details:")
        print("- Red {}".format(red))
        print("- Green {}".format(green))
        print("- Blue {}".format(blue))
        print("- Hex #{:02x}{:02x}{:02x}".format(red, green, blue))
        print("- R-byte(base-2): {}".format(format(red, "08b")))
        print("- G-byte(base-2): {}".format(format(green, "08b")))
        print("- B-byte(base-2): {}".format(format(blue, "08b")))
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
