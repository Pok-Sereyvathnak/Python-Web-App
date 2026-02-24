def find_minimum_value(numbers):
    minimum_value = 0
    for i in range (0,len(numbers)-1):
        if numbers[i] < numbers[i+1]:
            minimum_value = numbers[i]
    return minimum_value
def find_maximum_value(numbers):
    maximum_value = 0
    for i in range (0,len(numbers)-1):
        if numbers[i] > numbers[i+1]:
            maximum_value = numbers[i]
    return maximum_value
# def analyze_numbers(numbers):
#     # min_num, max_num,avg_num = 0,0,0
#     min_num = min(numbers)
#     max_num = max(numbers)
#     avg_num = sum(numbers)/len(numbers)
#     return min_num, max_num,avg_num
# tuple1 = analyze_numbers([5,2,9,1,7])
# print (tuple1)
def analyze_numbers(numbers):
    # min_num, max_num,avg_num = 0,0,0
    min_num = find_minimum_value(numbers)
    max_num = find_maximum_value(numbers)
    avg_num = sum(numbers)/len(numbers)
    return min_num, max_num,avg_num
tuple1 = analyze_numbers([5,2,9,1,7])
print (tuple1)



