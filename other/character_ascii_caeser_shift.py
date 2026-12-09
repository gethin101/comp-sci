user_input = str(input("Enter a single uppercase letter: "))
ascii = ord(user_input)

updated_ascii = ascii + 3

if updated_ascii >= 90:
    updated_ascii -= 26

to_character = chr(updated_ascii)

print(f"New character: {to_character} ")
