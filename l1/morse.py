from pydoc import text
import sys

letter_to_code = {
    "A": ".-",   "B": "-...", "C": "-.-.", "D": "-..",
    "E": ".",    "F": "..-.", "G": "--.",  "H": "....",
    "I": "..",   "J": ".---", "K": "-.-",  "L": ".-..",
    "M": "--",   "N": "-.",   "O": "---",  "P": ".--.",
    "Q": "--.-", "R": ".-.",  "S": "...",  "T": "-",
    "U": "..-",  "V": "...-", "W": ".--",  "X": "-..-",
    "Y": "-.--", "Z": "--.."
}

def text_to_morse(text: str) -> str:
    output = ""

    # print(text.upper().strip())
    for character in text.upper().strip():
        if character in letter_to_code:
            output += letter_to_code[character] + " "
        elif character == " " and output[-2] != "/":
            output += "/ "
        # print(character, output)
    output += "|"
    return output

if __name__ == "__main__":
    input_file = sys.argv[1]
    # input_file = "plik.txt"

    with open(input_file, "r") as f:
        lines = [i.strip() for i in f.readlines()]

    output = []
    for line in lines:

        print(text_to_morse(line))
        output.append(text_to_morse(line))

    # expected_output = [".- .-.. .- / -- .- / -.- --- - .-", ".- / -.- --- - / -- .- / .- .-.. .", ".- -... / -.-."]
