nums = [10, 5, 2, 8, 1]
first = second = third = float('inf')
for i in nums:
    if i>first:
        third=second
        first=second
        first=i
    elif i<second:
        third=second
        second=i
    elif i<third:
        third=i
print(third)