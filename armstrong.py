x = 153
original = x
sum_digits = 0
no = 0

# First count digits
temp = x
while temp > 0:
    temp //= 10
    no += 1

# Now calculate sum of digits^no
temp = x
while temp > 0:
    digit = temp % 10      # Get digit FIRST
    sum_digits += digit ** no  # digit^total_digits
    temp //= 10

if original == sum_digits:
    print("armstrong")
else:
    print("not armstrong")
