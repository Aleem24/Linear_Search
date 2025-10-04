def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

numbers = []
input_count = int(input("Enter the size of the array: "))

while(input_count):
    element = int(input("=>"))
    numbers.append(element)
    input_count -= 1

target = int(input("Enter the number which you want to find: "))
result = linear_search(numbers, target)

if result != -1:
    print(f"Element {target} found in {result}")
else:
    print(f"Element {target} not found in {result}")