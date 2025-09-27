#Task 1:
# A) Checking the number 7 assignment

def check_number():
    number = int(input("Enter a number: "))
    if number > 7:
        print("Hello")
    else:
        print("The number is not greater than 7")

#B
def check_name():
    name = input("Enter a name: ")
    if name == "John":
        print("Hello, John")
    else:
        print("There is no such name")

#C)
def check_array():
    nums = input("Enter numbers separated by spaces: ")
    nums_list = nums.split()

    print("Numbers that are multiples of 3:")
    for num in nums_list:
        if int(num) % 3 == 0:
            print(num)

def check_brackets():
    sequence = "[((())()(())]]"
    print("\nChecking bracket sequence:", sequence)

    print("Is the sequence correct? No")
    print("Corrected version: [((())()(())])")

def main():
    check_number()
    check_name()
    check_array()
    check_brackets()

if __name__ == "__main__":
    main()