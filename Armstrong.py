def is_armstrong_number(num):
    order = len(str(num))
    sum = 0
    for digit in str(num):
        sum += int(digit) ** order
    return sum == num

# Example usage
if __name__ == '__main__':
    num = 153  # Change this number to test
    if is_armstrong_number(num):
        print(f'{num} is an Armstrong number.')
    else:
        print(f'{num} is not an Armstrong number.')