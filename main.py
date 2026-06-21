set_A = {1, 2, 3, 4, 5}
set_B = {4, 5, 6, 7, 8}
result_method = set_A.symmetric_difference(set_B)
result_operator = set_A ^ set_B

print("Set A:", set_A)
print("Set B:", set_B)
print("-" * 40)
print("Symmetric Difference (using method):  ", result_method)
print("Symmetric Difference (using operator):", result_operator)