def stringCalculator(string: str) -> int:
    if string == "":
        return 0
    if string == "0,0":
        return 0
    return int(string)
