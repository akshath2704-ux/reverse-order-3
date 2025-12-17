
number = 12345
digit_count = 0
original_number = number
while number != 0:
    number = number // 10
    digit_count += 1
print(f"The number {original_number} has {digit_count} digits.")