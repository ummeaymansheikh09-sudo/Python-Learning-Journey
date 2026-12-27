numbers = [1,2,3,5,6,7,8,10]

last_item = numbers[-1]

i = 1
j = i
print("Missing numbers : ",end = " ")
while i != last_item + 1:
    if i == numbers[j-1]:
        i += 1
        j += 1
    else:
        print(i , end = "  ")
        i += 1