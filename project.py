

print("=== Power Calculator ===")
base = int(input("Enter the base number: "))
exponent = int(input("Enter the power (exponent): "))
# starts at 1 because multiplying by 1 changes nothing,
# the way adding 0 changes nothing
result = 1
for i in range(1, exponent + 1):
    result = result * base
    print("Step", i, ": result =", result)
print("\nAnswer:", base, "to the power", exponent, "=", result)