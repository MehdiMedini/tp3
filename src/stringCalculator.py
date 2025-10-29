def stringCalculator(string: str) -> int:
    if string == "":
        return 0
    if "," in string:
        number: list[str] = string.split(",")
        return int(number[0]) + int(number[1])
    return int(string)
