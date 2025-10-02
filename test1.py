def process_number(numbers):
    max_num = max(numbers)
    min_num = min(numbers)
    sum_num = sum(numbers)
    ave = sum_num / (len(numbers))
    o_num_sum = 0
    for num in numbers:
        if num % 2 == 0:
            o_num_sum = o_num_sum + num
    return(max_num,min_num,ave,o_num_sum)

word = input("请输入数字，用逗号隔开")
numbers=[]
for number in word.split("，"):
        number = int(number)
        numbers.append(number)
print(process_number(numbers))