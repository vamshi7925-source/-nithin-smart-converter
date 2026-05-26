# ==========================================
# AUTO BINARY CONVERTER
# ==========================================

from datetime import datetime


# ---------- TEXT TO BINARY ----------
def text_to_binary(text):
    return ' '.join(format(ord(char), '08b') for char in text)


# ---------- BINARY TO TEXT ----------
def binary_to_text(binary):

    binary_list = binary.split()

    # Validation
    for b in binary_list:

        if len(b) != 8:
            raise ValueError("Binary must contain 8 bits.")

        if not all(bit in '01' for bit in b):
            raise ValueError("Only 0 and 1 allowed.")

    return ''.join(chr(int(b, 2)) for b in binary_list)


# ---------- SAVE HISTORY ----------
def save_history(input_data, output_data):

    with open("history.txt", "a") as file:

        file.write("\n=========================\n")
        file.write(f"Time   : {datetime.now()}\n")
        file.write(f"Input  : {input_data}\n")
        file.write(f"Output : {output_data}\n")


# ---------- MAIN PROGRAM ----------
print("\n===================================")
print("      SMART BINARY CONVERTER")
print("===================================")
print("Type 'exit' to close program")

while True:

    user_input = input("\nEnter Text or Binary:\n> ")

    # Exit condition
    if user_input.lower() == "exit":

        print("\nProgram Closed Successfully")
        break

    try:

        # Detect Binary
        is_binary = all(char in '01 ' for char in user_input)

        if is_binary:

            result = binary_to_text(user_input)

            print("\nConverted Text:")
            print(result)

        else:

            result = text_to_binary(user_input)

            print("\nBinary Code:")
            print(result)

        # Save history
        save_history(user_input, result)

    except Exception as error:

        print("\nInvalid Input!")
        print("Error:", error)