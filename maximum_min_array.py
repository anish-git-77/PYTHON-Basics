numbers = [15, 58, 30, 97]
max_val = numbers[0]
min_val = numbers[0]
for i in numbers[1:]:
    if i > max_val:
        max_val = i
    if i < min_val:
        min_val = i
print("Max:", max_val)  # 97
print("Min:", min_val)  # 15
