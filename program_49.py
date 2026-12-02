
# Program 49: Cumulative Average Using a Closure

def create_average():
    numbers = []

    def calculate_average(num):
        numbers.append(num)
        average = sum(numbers) / len(numbers)
        print("Cumulative Average:", average)

    return calculate_average


average_function = create_average()

n = int(input("Enter number of values: "))

for i in range(n):
    num = int(input("Enter number: "))
    average_function(num)
